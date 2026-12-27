"""Run from the root of ENGRAM. Requires NumPy."""
import csv
import importlib
from multiprocessing import Pool
net=importlib.import_module('14')
import numpy as np
from itertools import combinations

RANKS=(1,2,4,8,16)

def discover(X,Y):
    """Cross-validated improvement over the best comparator without the feature."""
    bins=np.clip(((X+1)*4).astype(int),0,7).T
    cut=len(X)//2
    mean=Y[:cut].mean(0)
    def loss(ids,n):
        sums=np.zeros((n,Y.shape[1]))
        np.add.at(sums,ids[:cut],Y[:cut])
        counts=np.bincount(ids[:cut],minlength=n)[:,None]
        pred=np.divide(sums,counts,out=np.tile(mean,(n,1)),where=counts>0)
        return ((Y[cut:]-pred[ids[cut:]])**2).mean(0)
    singles=np.array([loss(col,8) for col in bins])
    gain=((Y[cut:]-mean)**2).mean(0)-singles
    for i,j in combinations(range(len(bins)),2):
        joint=loss(bins[i]*8+bins[j],64)
        gain[i]=np.maximum(gain[i],singles[j]-joint)
        gain[j]=np.maximum(gain[j],singles[i]-joint)
    return [np.flatnonzero(col>=.02) for col in gain.T]

def risk_model(features,y):
    mean=features.mean(0)
    scale=np.maximum(features.std(0),1e-8)
    def design(f):
        return np.column_stack((np.ones(len(f)),(f-mean)/scale))
    X=design(features)
    w=np.zeros(X.shape[1])
    penalty=np.eye(len(w))*2
    penalty[0,0]=1e-6
    def probability(x):
        return 1/(1+np.exp(-np.clip(x@w,-35,35)))
    for _ in range(30):
        p=probability(X)
        H=X.T@((p*(1-p))[:,None]*X)+penalty
        step=np.linalg.solve(H,X.T@(p-y)+penalty@w)
        w-=step
        if np.max(abs(step))<1e-8:
            break
    return lambda f:probability(design(f))

def run(seed):
    encode,decode,data,_=net.fit((8,seed,'base',0))
    train,q,labels=data(8192)
    H=encode(train)[1]
    rng=np.random.default_rng([1404,seed])
    original=decode(H,q)
    changes=[]
    for i in range(16):
        altered=train.copy()
        rng.shuffle(altered[:,i])
        changes.append((decode(encode(altered)[1],q)!=original).mean(0))
    effects=np.array(changes).T
    maps={
        'due':np.sort(np.argsort(-effects,axis=1,kind='stable')[:,:2],axis=1),
        'soglia':[np.flatnonzero((v>0)&(v>=.25*v.max())) for v in effects],
        'supervisionato':discover(train,labels)}
    null=discover(train,rng.permutation(labels))

    def indices(bits,want):
        ids=np.empty(len(want),int)
        for flag in (True,False):
            pick=want==flag
            ids[pick]=rng.choice(np.flatnonzero(bits==flag),pick.sum())
        return ids

    def examples(n):
        X=rng.uniform(-1,1,(n,16))
        questions=rng.choice([-1.,1.],size=(n,8))
        z=encode(X)[1]
        logits=decode(z,questions,raw=True)
        y=net.evaluate(X,range(8))
        pool=rng.uniform(-1.5,1.5,(16384,16))
        L=net.evaluate(pool,range(8))
        for j in range(8):
            ids=indices(L[:,j],~y[:,j])
            assert (L[ids,j]!=y[:,j]).all()
            donor=encode(pool[ids])[1]
            yield z,donor,questions,logits,y[:,j]==(questions[:,j]>0)

    def inputs(batch,B,j):
        z,donor,questions,logits,_=batch
        delta=donor-z
        step=(delta@B)@B.T
        dm=decode(donor,questions,raw=True)[:,j]
        rm=logits[:,j]
        rest=np.delete(abs(logits),j,axis=1)
        norm=lambda x:np.linalg.norm(x,axis=1)
        return np.column_stack((abs(rm),abs(dm),(rm>0)!=(dm>0),rest.min(1),
                                rest.mean(1),norm(step),norm(delta),abs(step@B[:,0]),
                                abs(z@B[:,0]),abs(donor@B[:,0])))

    def outcomes(batch,B,j):
        z,donor,questions,logits,correct=batch
        out=decode(z+((donor-z)@B)@B.T,questions)
        hit=out[:,j]!=correct
        other=np.delete(out!=(logits>0),j,axis=1).any(1)
        return hit&~other,other

    val=list(examples(1024))
    fit=list(examples(2048))
    test=list(examples(2048))
    selection=[]
    curves=[]
    for j,name in enumerate(net.names):
        mask=labels[:,j]
        u=H[mask].mean(0)-H[~mask].mean(0)
        u/=np.linalg.norm(u)
        ids=indices(mask,~mask)
        cache={}
        for method,mapping in maps.items():
            cols=mapping[j]
            key=tuple(cols)
            if key not in cache:
                U=u[:,None]
                if len(cols):
                    altered=train.copy()
                    altered[:,cols]=train[ids][:,cols]
                    diff=encode(altered)[1]-H
                    diff-=(diff@u)[:,None]*u
                    V=np.linalg.svd(diff,full_matrices=False)[2]
                    U=np.column_stack((u,V[:15].T))
                assert np.allclose(U.T@U,np.eye(U.shape[1]))
                options=[r for r in RANKS if r<=U.shape[1]]
                best=max(options,key=lambda r:outcomes(val[j],U[:,:r],j)[0].mean())
                cache[key]=U[:,:best]
            B=cache[key]
            if method=='supervisionato':
                train_ok=outcomes(fit[j],B,j)[0]
                model=risk_model(inputs(fit[j],B,j),train_ok)
                pred=model(inputs(test[j],B,j))
                assert np.isfinite(pred).all()
            good,other=outcomes(test[j],B,j)
            truth=[2*j] if name=='Fascia' else [2*j,2*j+1]
            selection.append([seed,name,method,' '.join(map(str,cols)),len(cols),
                              int(list(cols)==truth),B.shape[1],good.sum(),other.sum(),
                              len(null[j]) if method=='supervisionato' else ''])
            if method!='supervisionato':
                continue
            order=np.argsort(-pred,kind='stable')
            brier=((pred-good)**2).mean()
            ref=((train_ok.mean()-good)**2).mean()
            for pct in (25,50,75,100):
                take=order[:len(order)*pct//100]
                saved=good[take].sum()
                missed=good.sum()-saved
                avoided=len(order)-len(take)-missed
                assert missed+saved==good.sum() and avoided>=0
                curves.append([seed,name,pct,len(take),saved,missed,avoided,
                               other[take].sum(),round(brier,8),round(ref,8)])
    return selection,curves

if __name__=='__main__':
    with Pool(6) as pool:
        results=pool.map(run,range(12))
    for idx,(suffix,fields) in enumerate([
        ('-ingressi','seed relazione metodo ingressi numero esatto rango successi interferenze n_null'),
        ('','seed relazione copertura accettati successi persi evitati interferenze brier brier_base')]):
        with open('dati/14D'+suffix+'.csv','w',newline='') as f:
            writer=csv.writer(f,lineterminator='\n')
            writer.writerow(fields.split())
            for result in results:
                writer.writerows(result[idx])
