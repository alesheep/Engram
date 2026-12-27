"""Run from repository root with Python and NumPy."""
import csv
import importlib
from multiprocessing import Pool
net=importlib.import_module('14')
import numpy as np

RANKS=[1,2,4,8,16]

def run(seed):
    encode,decode,data,_=net.fit((8,seed,'base',0))
    train,q,labels=data(8192)
    H=encode(train)[1]
    rng=np.random.default_rng([1403,seed])
    original=decode(H,q)
    changes=[]
    for i in range(16):
        altered=train.copy()
        rng.shuffle(altered[:,i])
        changes.append((decode(encode(altered)[1],q)!=original).mean(0))
    inferred=np.sort(np.argsort(-np.array(changes),axis=0,kind='stable')[:2].T,axis=1)

    def sample(bits,want):
        ids=np.empty(len(want),int)
        for flag in (True,False):
            pick=want==flag
            ids[pick]=rng.choice(np.flatnonzero(bits==flag),pick.sum())
        return ids

    def basis(j):
        mask=labels[:,j]
        u=H[mask].mean(0)-H[~mask].mean(0)
        u/=np.linalg.norm(u)
        ids=sample(mask,~mask)
        def directions(pair):
            altered=train.copy()
            altered[:,pair]=train[ids][:,pair]
            diff=encode(altered)[1]-H
            diff-=(diff@u)[:,None]*u
            V=np.linalg.svd(diff,full_matrices=False)[2]
            U=np.column_stack((u,V[:15].T))
            assert np.allclose(U.T@U,np.eye(16))
            return U
        known=directions([2*j,2*j+1])
        estimated=directions(inferred[j])
        random=[np.linalg.qr(np.column_stack((u,rng.normal(size=64))))[0] for _ in range(4)]
        return known,estimated,random

    bases=[basis(j) for j in range(8)]
    def examples(n):
        X=rng.uniform(-1,1,(n,16))
        questions=rng.choice([-1.,1.],size=(n,8))
        z=encode(X)[1]
        base=decode(z,questions)
        y=net.evaluate(X,range(8))
        pool=rng.uniform(-1.5,1.5,(16384,16))
        L=net.evaluate(pool,range(8))
        for j in range(8):
            ids=sample(L[:,j],~y[:,j])
            assert (L[ids,j]!=y[:,j]).all()
            delta=encode(pool[ids])[1]-z
            correct=y[:,j]==(questions[:,j]>0)
            initial=base[:,j]==correct
            def metrics(B):
                out=decode(z+(delta@B)@B.T,questions)
                hit=out[:,j]!=correct
                other=np.delete(out!=base,j,axis=1).any(1)
                clean=hit&~other
                return np.array([clean.mean(),hit.mean(),other.mean(),clean[initial].mean(),initial.mean()])
            yield metrics

    def grid(j,metrics):
        return np.array([[metrics(U[:,:r]) for r in RANKS] for U in bases[j][:2]])

    validation=np.array([grid(j,m)[:,:,0] for j,m in enumerate(examples(1024))])
    adaptive=validation.argmax(axis=2)
    single=validation.mean(axis=0).argmax(axis=1)
    rows=[]
    for j,m in enumerate(examples(2048)):
        results=grid(j,m)
        U,_,random=bases[j]
        def record(method,rank,values):
            rows.append([seed,net.names[j],*inferred[j],method,rank,*np.round(100*values,6)])
        record('prima',1,results[0,0])
        record('seconda',1,m(U[:,1:2]))
        record('casuale',2,np.mean([m(B) for B in random],axis=0))
        record('entrambe',2,results[0,1])
        for method,b,k in [('nota',0,adaptive[j,0]),('fisso2',1,1),
                            ('unico',1,single[1]),('adattivo',1,adaptive[j,1])]:
            record(method,RANKS[k],results[b,k])
    return rows,validation

if __name__=='__main__':
    with Pool(6) as pool:
        output=pool.map(run,range(12))
    with open('dati/14C.csv','w',newline='') as f,open('dati/14C-validazione.csv','w',newline='') as v:
        w=csv.writer(f,lineterminator='\n')
        p=csv.writer(v,lineterminator='\n')
        w.writerow('seed relazione x y metodo rango netto bersaglio altre condizionato base'.split())
        p.writerow('seed relazione mappa rango netto'.split())
        for s,(rows,val) in enumerate(output):
            w.writerows(rows)
            for (j,b,k),score in np.ndenumerate(val):
                p.writerow([s,net.names[j],['nota','stimata'][b],RANKS[k],round(100*score,6)])
