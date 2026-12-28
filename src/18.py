"""ENGRAM 18 A-C. Run python3 src/18.py from the repository root."""
import importlib
from multiprocessing import Pool
import csv
from pathlib import Path

S = importlib.import_module('17')
np, M = S.np, S.M
from scipy.special import expit

SEEDS = range(5000,5003)


def init(seed):
    r = np.random.default_rng([18, seed])
    weights = []
    for a,b in [(2,12),(14,24),(24,16),(28,8),(10,48),(48,32),(32,1)]:
        weights.extend([r.normal(0,(2/(a+b))**.5,(a,b)), np.zeros(b)])
    return weights


def dense(q, i, x, linear=False):
    a = x @ q[i] + q[i+1]
    return a if linear else np.tanh(a)


def broadcast(x, n):
    return np.broadcast_to(x[:,None,:], (len(x),n,x.shape[1]))


def encode(q,x,y,blind=False,tape=None):
    # Batch, support, features. Pool positive embeddings, then negative ones.
    h = dense(q,0,x)
    alpha = y[:,:,None]/np.maximum(1,y.sum(1)[:,None,None])
    p = (alpha*h).sum(1)
    inp = np.concatenate([np.zeros_like(x) if blind else x,broadcast(p,x.shape[1])],2)
    a = dense(q,2,inp)
    b = dense(q,4,a)
    masked = np.where(y[:,:,None],-np.inf,b)
    idx = masked.argmax(1)
    neg = np.where(y.all(1)[:,None],0,masked.max(1))
    v = np.concatenate([p,neg],1)
    code = dense(q,6,v)
    if tape is not None:
        tape.extend([h,alpha,inp,a,b,idx,v])
    return code


def decode(q,code,z,tape=None):
    inp = np.concatenate([broadcast(code,z.shape[1]),z],2)
    h = dense(q,8,inp)
    g = dense(q,10,h)
    if tape is not None:
        tape.extend([inp,h,g])
    return dense(q,12,g,True)[:,:,0]


def loss_grad(q,x,y,z,t,blind=False):
    tape = []
    code = encode(q,x,y,blind,tape)
    logits = decode(q,code,z,tape)
    h,alpha,inp,a,b,idx,v,u,f,g = tape
    grad = [None]*len(q)
    def back(i,src,out,d):
        if out is not None:
            d = d*(1-out*out)
        grad[i] = src.reshape(-1,src.shape[-1]).T @ d.reshape(-1,d.shape[-1])
        grad[i+1] = d.reshape(-1,d.shape[-1]).sum(0)
        return d @ q[i].T
    d = back(12,g,None,((expit(logits)-t)/t.size)[:,:,None])
    d = back(10,f,g,d)
    dc = back(8,u,f,d)[:,:,:8].sum(1)
    dv = back(6,v,code,dc)
    db = np.zeros_like(b)
    db[np.arange(len(x))[:,None],idx,np.arange(16)] = dv[:,12:]*(~y.all(1))[:,None]
    di = back(2,inp,a,back(4,a,b,db))
    dp = dv[:,:12]+di[:,:,2:].sum(1)
    back(0,x,h,alpha*dp[:,None,:])
    return (np.logaddexp(0,logits)-t*logits).mean(),grad


def batch(r,n=16):
    c = r.uniform(-.45,.45,(n,1,2))
    h = r.uniform(.20,.38,(n,1,2))
    x = r.uniform(-1,1,(n,64,2))
    y = (abs(x-c)<h).all(2)
    z = r.uniform(-1,1,(n,64,2))
    z[:,:32] = c+h*z[:,:32]
    out = z[:,32:]
    while True:
        bad = (abs(out-c)<h).all(2)
        if not bad.any():
            break
        out[bad] = r.uniform(-1,1,(bad.sum(),2))
    t = np.broadcast_to(np.arange(64)<32,(n,64))
    return x,y,z,t


def gradient_check():
    r = np.random.default_rng(18000)
    q = init(18000)
    args = batch(r,4)
    for blind in (False,True):
        _,grad = loss_grad(q,*args,blind)
        for k,w in enumerate(q):
            d = r.normal(size=w.shape)
            d /= np.linalg.norm(d)
            def value(eps):
                p = q.copy()
                p[k] = w+eps*d
                return loss_grad(p,*args,blind)[0]
            slope = (value(1e-6)-value(-1e-6))/2e-6
            assert np.isclose(slope,(grad[k]*d).sum(),atol=2e-7), (k,slope)


def train(job):
    seed,blind = job
    q = init(seed)
    r = np.random.default_rng([1801,seed])
    m = [np.zeros_like(w) for w in q]
    v = [np.zeros_like(w) for w in q]
    trace = []
    for i in range(1,4001):
        loss,grad = loss_grad(q,*batch(r),blind)
        trace.append(loss)
        lr = .003 if i<=3200 else .0008
        for j,g in enumerate(grad):
            m[j] = .9*m[j]+.1*g
            v[j] = .999*v[j]+.001*g*g
            q[j] -= lr*(m[j]/(1-.9**i))/(np.sqrt(v[j]/(1-.999**i))+1e-8)
    assert np.isfinite(trace).all()
    print(seed,blind,np.mean(trace[:100]),np.mean(trace[-100:]),flush=True)
    return q


def balanced(pred,t):
    return 50*(pred[t].mean()+(~pred[~t]).mean())


def reference(args):
    s,geo = args
    rows = []
    for ellipse in (False,True):
        x,y,z,t = S.task(s,ellipse)
        near = M.cKDTree(x).query(z,21)[1]
        scores = {'k'+str(k):balanced(y[near[:,:k]].sum(1)>k//2,t) for k in (1,3,5,21)}
        if y.any() and not y.all():
            scores['raw'] = balanced(M.apply(S.balanced_fit(x,y,s),z),t)
            scores['geo'] = balanced(M.apply(geo,S.features(z,S.encode(x,y))),t)
        else:
            scores.update(raw=50.,geo=50.)
        rows.append(dict(task=s,shape='ellipse' if ellipse else 'rectangle',
                         positives=int(y.sum()),**scores))
    return rows


def save(name,rows):
    with open(Path('dati')/('18'+name+'.csv'),'w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k:round(float(v),7) if isinstance(v,(float,np.floating)) else v
                             for k,v in row.items()})


def baselines():
    geo = S.shared_model()
    with Pool(6) as pool:
        return sum(pool.map(reference,[(s,geo) for s in range(5100,5200)],chunksize=1),[])


def fixed_support(s,n):
    r = np.random.default_rng(s)
    c,h = r.uniform(-.45,.45,2), r.uniform(.20,.38,2)
    r = np.random.default_rng([1802,s,n])
    x = r.uniform(-1,1,(64,2))
    x[:n] = c+x[:n]*h
    while True:
        bad = (abs(x[n:]-c)<h).all(1)
        if not bad.any():
            break
        x[n:][bad] = r.uniform(-1,1,(bad.sum(),2))
    return x,np.arange(64)<n


def compare(args):
    s,models = args
    A,B = [],[]
    for ellipse in (False,True):
        x,y,z,t = S.task(s,ellipse)
        sets = [(x,y)] + ([] if ellipse else [fixed_support(s,n) for n in (2,5,10)])
        X,Y = map(np.stack,zip(*sets))
        r = np.random.default_rng([1803,s])
        altered = np.where(Y[:,:,None],X,r.uniform(-1,1,X.shape))
        perm = r.permutation(y)
        def scores(q,codes):
            return [balanced(decode(q,c[None],z[None])[0]>0,t) for c in codes]
        for seed,(q,blind) in models.items():
            full = scores(q,encode(q,X,Y))
            hidden = scores(blind,encode(blind,X,Y,True))
            noise = scores(q,encode(q,altered,Y))
            shuffled = scores(q,encode(q,x[None],perm[None]))[0]
            A.append(dict(task=s,shape='ellipse' if ellipse else 'rectangle',
                          seed=seed,full=full[0],shuffle=shuffled))
            if not ellipse:
                for j,label in enumerate(('natural','2','5','10')):
                    B.append(dict(task=s,seed=seed,setting=label,full=full[j],
                                  blind=hidden[j],replace=noise[j]))
    return A,B


def interpolate(args):
    s,models = args
    r = np.random.default_rng(s)
    c = r.uniform([-.15,-.45],[.15,.45])
    h = r.uniform(.20,.38,2)
    x,z = r.uniform(-1,1,(64,2)),r.uniform(-1,1,(10000,2))
    def member(u,a):
        return (abs(u-c-[.6*(a-.5),0])<h).all(1)
    X = np.stack([x,x])
    Y = np.stack([member(x,a) for a in (0,1)])
    diff = member(z,0)^member(z,1)
    idx = r.permutation(len(x))
    rows = []
    for seed,(q,_) in models.items():
        codes = encode(q,X,Y)
        swapped = encode(q,X[:,idx],Y[:,idx])
        err = abs(codes-swapped).max()
        def prob(code):
            return expit(decode(q,code[None],z[None])[0])
        left,right = map(prob,codes)
        changes = sum(int(((prob(swapped[i])>.5)!=(p>.5)).sum()) for i,p in enumerate([left,right]))
        both = 100*((left>.5)==member(z,0))[diff].astype(float).dot(
            ((right>.5)==member(z,1))[diff])/diff.sum()
        for a in (.25,.50,.75):
            t = member(z,a)
            latent = prob((1-a)*codes[0]+a*codes[1])
            ref = [balanced(p>.5,t) for p in (left,right)]
            nearest = np.mean(ref) if a==.5 else ref[int(a>.5)]
            rows.append(dict(task=s,seed=seed,alpha=a,discordant=int(diff.sum()),both=both,
                latent=balanced(latent>.5,t),nearest=nearest,
                output=balanced(((1-a)*left+a*right)>.5,t),order_changes=changes,
                max_code_delta=f'{err:.4e}'))
    return rows


def evaluate(models,refs):
    with Pool(6) as pool:
        results = pool.map(compare,[(s,models) for s in range(5100,5200)])
        C = pool.map(interpolate,[(s,models) for s in range(5200,5300)])
    A,B = zip(*results)
    save('ref',refs)
    save('A',sum(A,[]))
    save('B',sum(B,[]))
    save('C',sum(C,[]))


if __name__=='__main__':
    gradient_check()
    jobs = [(s,b) for s in SEEDS for b in (False,True)]
    with Pool(6) as pool:
        nets = pool.map(train,jobs)
    models = {s:nets[2*i:2*i+2] for i,s in enumerate(SEEDS)}
    evaluate(models,baselines())
