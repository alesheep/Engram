"""ENGRAM 17. From root: python3 src/17.py [A B C]."""
import csv
import importlib
import sys
from multiprocessing import Pool

M = importlib.import_module('16')
np = M.np


def votes(x, y, z):
    return y[M.cKDTree(x).query(z, 21)[1]].sum(1)


def box(x, y):
    points = x[y]
    if len(points):
        points = points[votes(x, y, points) >= 12]
    if not len(points):
        return np.array([[1, 1], [-1, -1]], dtype='f')
    return np.array([points.min(0), points.max(0)], dtype='f')


def inside(z, bounds):
    return ((z >= bounds[0]) & (z <= bounds[1])).all(1)


def history(s):
    block = 'A' if s < 3100 else 'B'
    p = M.fresh(s)
    cs = M.boxes(s)
    z = M.rng(s, 2).uniform(-1, 1, (100000, 2))
    w = M.predict(p, z) ^ M.truth(z)
    regions = M.masks(z, cs)
    rows = []
    q = None
    low, high = np.ones(2), -np.ones(2)
    bounds, shuffled, archive = [], [], []
    for j in range(5):
        day = j + 1
        visited = z[:, 0] < -1 + .4 * day
        areas = regions[:day]
        out = ~np.logical_or.reduce(areas)
        edge = np.logical_or.reduce([abs((abs(z-c)-[.12,.32]).max(1)) < .04 for c in cs[:day]])

        def score(name, g):
            m = M.measure(w, g, areas)
            harm = out & g & ~w
            def part(mask):
                return 100 * (harm & mask).sum() / out.sum()
            future = (~visited) & np.logical_or.reduce(regions)
            rows.append(dict(block=block, seed=s, day=day, method=name,
                             mean=np.mean([m['r'+str(k+1)] for k in range(day)]),
                             edge=part(edge), far=part(~edge), seen=part(visited),
                             future_regions=part(future), future_rest=part(~visited & ~future), **m))

        n = 8192 if block == 'A' else 2048
        X = M.rng(s, 3, j).uniform([-1+.4*j,-1],[-.6+.4*j,1],(n,2))
        labels = M.truth(X) ^ M.masks(X, [cs[j]])[0]
        base = M.predict(p, X)
        Y = labels ^ base
        x, y = X[:2048], Y[:2048]
        if block == 'A':
            archive.append((X, Y))
            bounds.append(box(x, y))
            shuffled.append(box(x, M.rng(s, 70, j).permutation(labels[:2048]) ^ base[:2048]))
        low = np.minimum(low, x.min(0)).astype('f')
        high = np.maximum(high, x.max(0)).astype('f')
        if j:
            u = M.rng(s, 4, j).uniform([-1,-1],[-1+.4*j,1],(2048,2))
            x, y = np.vstack([x,u]), np.r_[y,M.apply(q,u)]
        init = None if q is None else [a.astype(float) for a in q]
        q = M.reload(M.train(x,y,100*s+j,init))
        g = M.apply(q,z)
        if block == 'B':
            score('free', g)
            score('support', g & inside(z,(low,high)))
            score('known', g & visited)
    if block == 'A':
        score('pseudo',g)
        score('box',np.logical_or.reduce([inside(z,b) for b in bounds]))
        score('shuffle',np.logical_or.reduce([inside(z,b) for b in shuffled]))
        for n in (2048,8192):
            X,Y = [np.concatenate([a[:n] for a in group]) for group in zip(*archive)]
            v = votes(X,Y,z)
            if n==2048:
                score('vote11',v>=11)
            score('vote12' if n==2048 else 'dense12',v>=12)
    return rows


def write(block, groups):
    rows = sum(groups, [])
    keys = list(dict.fromkeys(k for row in rows for k in row))
    with open('dati/17'+block+'.csv','w',newline='') as stream:
        writer = csv.DictWriter(stream,fieldnames=keys,lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k:round(float(v),7) if isinstance(v,np.floating) else v for k,v in row.items()})
    print(block,len(rows),flush=True)


def task(s, ellipse=False, training=False):
    r = np.random.default_rng(s)
    c = r.uniform(-.45,.45,2)
    h = r.uniform(.20,.38,2)
    def member(x):
        d = abs(x-c)/h
        return (d*d).sum(1)<4/np.pi if ellipse else d.max(1)<1
    x = r.uniform(-1,1,(64,2))
    z = r.uniform(-1,1,(128 if training else 10000,2))
    return x,member(x),z,member(z)


def encode(x,y):
    if not y.any():
        return None
    a,b = x[y].min(0),x[y].max(0)
    return np.array([(a+b)/2,np.maximum(.05,(b-a)/2)])


def features(x,code):
    return abs(x-code[0])/code[1]


def balanced_fit(x,y,s):
    # Uniform resampling within each class. Same optimizer as 16.
    r = np.random.default_rng([1700,s])
    groups = [np.where(y==label)[0] for label in (False,True)]
    ids = np.concatenate([r.choice(g,len(y),replace=True) for g in groups])
    return M.train(x[ids],y[ids],s)


def shared_model():
    data = []
    for i in range(1000):
        x,y,z,t = task([3200,i],training=True)
        code = encode(x,y)
        if code is not None:
            data.append((features(z,code),t))
    X,Y = map(np.concatenate,zip(*data))
    print('training tasks with positives',len(data),flush=True)
    return balanced_fit(X,Y,3200)


def transfer(args):
    s,shared = args
    rows = []
    for ellipse in (False,True):
        x,y,z,t = task(s,ellipse)
        code = encode(x,y)
        def record(name,g):
            sens = 100*g[t].mean()
            spec = 100*(~g[~t]).mean()
            rows.append(dict(block='C',seed=s,shape='ellipse' if ellipse else 'rectangle',
                             method=name,positives=int(y.sum()),sensitivity=sens,
                             specificity=spec,balanced=(sens+spec)/2))
        nn = y[M.cKDTree(x).query(z,21)[1]]
        for k in (1,3,5,21):
            record('k'+str(k),nn[:,:k].sum(1)>k//2)
        if code is None or y.all():
            for method in ('shared','raw','local','box','shuffle'):
                record(method,np.full(len(t),y.all()))
        else:
            u,v = features(x,code),features(z,code)
            record('shared',M.apply(shared,v))
            record('box',v.max(1)<=1)
            mixed = encode(x,M.rng(s,90).permutation(y))
            record('shuffle',M.apply(shared,features(z,mixed)))
            record('raw',M.apply(balanced_fit(x,y,s),z))
            record('local',M.apply(balanced_fit(u,y,s),v))
    return rows


if __name__=='__main__':
    for block in sys.argv[1:] or list('ABC'):
        if block=='C':
            shared = shared_model()
            with Pool(8) as pool:
                write(block,pool.map(transfer,[(s,shared) for s in range(3300,3400)],chunksize=1))
        else:
            start = {'A':3000,'B':3100}[block]
            with Pool(8) as pool:
                write(block,pool.map(history,range(start,start+24),chunksize=1))
