"""From repository root: python3 src/17DE.py [D E]."""
import importlib
import sys
from multiprocessing import Pool

S = importlib.import_module('17')
M, np = S.M, S.np


def sample(s, p, cs, j, stream, n):
    x = M.rng(s, stream, j).uniform([-1+.4*j, -1], [-.6+.4*j, 1], (n, 2))
    region = M.masks(x, [cs[j]])[0]
    return x, M.predict(p, x) ^ M.truth(x) ^ region, region


def pack(state):
    if state is None:
        return b''
    return b''.join(a.astype('<f4').tobytes() for a in state)


def unpack(blob):
    if not blob:
        return None
    assert len(blob) == 1364
    shapes = [(2,16), 16, (16,16), 16, 16, 1, (2,2)]
    parts = np.split(np.frombuffer(blob,'<f4'), [32,48,304,320,336,337])
    return [v.reshape(shape) for v,shape in zip(parts,shapes)]


def flip(state, x):
    if state is None:
        return np.zeros(len(x), bool)
    return M.apply(state[:-1], x) & S.inside(x, state[-1])


def candidate(s, j, x, y, state):
    bounds = np.array([x.min(0),x.max(0)],dtype='f')
    init = None
    if j:
        u = M.rng(s,4,j).uniform([-1,-1],[-1+.4*j,1],(2048,2))
        # Same raw teacher as 16C, support limits decisions at readout.
        v = M.apply(state[:-1],u) if state else np.zeros(len(u),bool)
        x,y = np.vstack([x,u]),np.r_[y,v]
    if state:
        init = [a.astype(float) for a in state[:-1]]
        bounds[0] = np.minimum(bounds[0],state[-1][0])
        bounds[1] = np.maximum(bounds[1],state[-1][1])
    return M.reload(M.train(x,y,100*s+j,init)) + [bounds]


def decision(policy, blob, proposed, probes, z, before):
    # Reopen the candidate from bytes, restore the checkpoint on rejection.
    active = unpack(pack(proposed))
    previous = unpack(blob)
    changes = [int((flip(active,u)==v).sum())-int((flip(previous,u)==v).sum())
               for u,v in probes]
    gain = 100*changes[-1]/512
    loss = max([-100*d/512 for d in changes[:-1]] or [0])
    accept = policy=='always' or (gain>=2 and (policy=='today' or loss<=1))
    restored = ''
    if not accept:
        active = unpack(blob)
        restored = int(pack(active)==blob and np.array_equal(flip(active,z),before))
        assert restored
    return active, int(accept), restored, gain, loss


def night(s):
    p, cs = M.fresh(s), M.boxes(s)
    z = M.rng(s,2).uniform(-1,1,(100000,2))
    w = M.predict(p,z)^M.truth(z)
    regions = M.masks(z,cs)
    rows = []
    for policy in ('always','today','history'):
        state, probes = None,[]
        for j in range(5):
            x,y,_ = sample(s,p,cs,j,3,2048)
            u,v,_ = sample(s,p,cs,j,172,512)
            probes = (probes if policy=='history' else [])+[(u,v)]
            blob = pack(state)
            before = flip(state,z)
            new = candidate(s,j,x,y,state)
            altered = rollback = ''
            if j==2:
                bad = new[:4]+[-new[4],-new[5],new[6]]
                _,accepted,rollback,_,_ = decision(policy,blob,bad,probes,z,before)
                altered = 1-accepted
            state,accepted,restored,gain,loss = decision(policy,blob,new,probes,z,before)
            g = flip(state,z)
            m = M.measure(w,g,regions[:j+1])
            past = z[:,0] < -1+.4*j
            target = w ^ np.logical_or.reduce(regions[:j+1])
            damage = 100*((before==target)&(g!=target))[past].mean() if j else ''
            rows.append(dict(seed=s,method=policy,day=j+1,accept=accepted,restore=restored,
                             altered_reject=altered,altered_restore=rollback,valid_gain=gain,
                             valid_max_loss=loss if j and policy=='history' else '',
                             interference=damage,new=m['r'+str(j+1)],
                             mean=np.mean([m['r'+str(i+1)] for i in range(j+1)]),**m))
    return rows


COST = np.array([1,4,16])


def stats(y, votes):
    # Index i represents threshold i+1. Prefix counts include vote zero.
    missed = np.cumsum(np.bincount(votes[y],minlength=22))
    harmful = (~y).sum()-np.cumsum(np.bincount(votes[~y],minlength=22))
    return missed,harmful


def risk(y,votes):
    missed,harmful = stats(y,votes)
    return 100*(missed+COST[:,None]*harmful)/len(y)


def best(a):
    return 21-int(np.argmin(a[::-1]))


def risk_story(s):
    p,cs = M.fresh(s),M.boxes(s)
    noise = M.rng(s,180).permutation([0,5,10,15,20])
    result = []
    for j in range(5):
        x,y,_ = sample(s,p,cs,j,3,2048)
        y ^= M.rng(s,181,j).random(len(y)) < noise[j]/100
        u,v,_ = sample(s,p,cs,j,182,1024)
        z,t,a = sample(s,p,cs,j,183,20000)
        valid = risk(v,S.votes(x,y,u))
        votes = S.votes(x,y,z)
        missed,harmful = stats(t,votes)
        inside_wrong = sum(stats(t[a],votes[a]))
        outside_harm = stats(t[~a],votes[~a])[1]
        result.append((noise[j],valid,missed,harmful,inside_wrong,a.sum(),outside_harm))
    return result


def prudence(pool):
    stories = pool.map(risk_story,range(3400,3424),chunksize=1)
    retrospective = best(sum(3*r[2]+int(COST.sum())*r[3] for story in stories for r in story))
    groups = []
    for s,story in enumerate(stories,3400):
        pooled = sum(r[1] for r in story)
        fixed = best(pooled.sum(0))
        rows = []
        for j,(noise,valid,missed,harmful,wrong,n,harm) in enumerate(story,1):
            for i,c in enumerate(COST):
                policies = dict(local=best(valid[i]),fixed=fixed,pooled=best(pooled[i]),
                                retrospective=retrospective,v11=10,v12=11,base=21)
                for name,k in policies.items():
                    rows.append(dict(seed=s,day=j,noise=noise,cost=c,method=name,votes=k+1,
                                     missed=missed[k],damage=harmful[k],
                                     risk=(missed[k]+c*harmful[k])/200,
                                     inside=n,wrong=wrong[k],outside_damage=harm[k]))
        groups.append(rows)
    S.write('D',groups)


if __name__=='__main__':
    with Pool(8) as pool:
        for block in sys.argv[1:] or ['D','E']:
            if block=='D':
                prudence(pool)
            elif block=='E':
                S.write('E',pool.map(night,range(3500,3524),chunksize=1))
            else:
                raise ValueError(block)
