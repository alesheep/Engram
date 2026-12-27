"""Run from repo root. Regenerates 14B only."""
import csv
import importlib
from multiprocessing import Pool
net=importlib.import_module('14')
import numpy as np

def run(seed):
    encode,decode,data,_=net.fit((8,seed,'base',0))
    train,_,labels=data(8192)
    H=encode(train)[1]
    # Check the original test stream without using it for the new estimates.
    old,oq,oy=data(2048)
    prior=(decode(encode(old)[1],oq)==(oy==(oq>0))).mean(0)
    rng=np.random.default_rng([1402,seed])
    n=2048
    X=rng.uniform(-1,1,(n,16))
    q=rng.choice([-1.,1.],size=(n,8))
    pool=rng.uniform(-1.5,1.5,(16384,16))
    y=net.evaluate(X,range(8))
    L=net.evaluate(pool,range(8))
    z=encode(X)[1]
    base=decode(z,q)
    target=y==(q>0)
    def sample(values,bits,want):
        ids=np.empty(len(want),int)
        for flag in (True,False):
            pick=want==flag
            ids[pick]=rng.choice(np.flatnonzero(bits==flag),pick.sum())
        return values[ids]
    rows=[]
    for j,name in enumerate(net.names):
        mask=labels[:,j]
        u=H[mask].mean(0)-H[~mask].mean(0)
        u/=np.linalg.norm(u)
        pair=slice(2*j,2*j+2)
        swap=train.copy()
        swap[:,pair]=sample(train[:,pair],mask,~mask)
        diff=encode(swap)[1]-H
        diff-=(diff@u)[:,None]*u
        V=np.linalg.svd(diff,full_matrices=False)[2]
        U=np.column_stack((u,V[:15].T))
        assert np.allclose(U.T@U,np.eye(16))
        R=np.linalg.qr(rng.normal(size=(64,16)))[0]
        donor=sample(pool,L[:,j],~y[:,j])
        same=sample(pool,L[:,j],y[:,j])
        delta=encode(donor)[1]-z
        null=encode(same)[1]-z
        ref=X.copy()
        ref[:,pair]=donor[:,pair]
        goal=~target[:,j]
        assert np.array_equal(net.evaluate(ref,range(8))[:,j]==(q[:,j]>0),goal)
        assert np.array_equal(net.evaluate(donor,range(8))[:,j]==(-q[:,j]>0),~goal)
        initial=base[:,j]==target[:,j]
        def metrics(out):
            hit=out[:,j]==goal
            other=np.delete(out!=base,j,axis=1).any(1)
            clean=hit&~other
            return hit.mean(),other.mean(),clean.mean(),clean[initial].mean()
        sensor=metrics(decode(encode(ref)[1],q))[2]
        for rank in (1,2,4,8,16):
            B=U[:,:rank]
            T=R[:,:rank]
            step=(delta@B)@B.T
            noise=(delta@T)@T.T
            norm=lambda x: np.linalg.norm(x,axis=1,keepdims=True)
            noise*=norm(step)/norm(noise)
            assert np.allclose(norm(step),norm(noise))
            control=metrics(decode(z+noise,q))[2]
            flip=(decode(z+(null@B)@B.T,q)[:,j]!=base[:,j]).mean()
            values=[initial.mean(),*metrics(decode(z+step,q)),control,flip,sensor,prior[j]]
            rows.append([seed,name,rank,*[round(x*100,6) for x in values]])
    return rows

if __name__=='__main__':
    with Pool(6) as pool:
        rows=sum(pool.map(run,range(12)),[])
    with open('dati/14B.csv','w',newline='') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow('seed relazione rango base bersaglio altre netto condizionato casuale stesso ingresso verifica14'.split())
        w.writerows(rows)
