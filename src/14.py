"""From repository root: python3 src/14.py (NumPy)."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from multiprocessing import Pool
import csv

names = ['Limite','Vicinanza','Somma','Segni','Cerchio','Fascia','Modulo','Picco']

def evaluate(a,indices):
    def rule(i,x,y):
        return (x>y,abs(x-y)<.6,x+y>0,x*y>0,x*x+y*y<.64,
                abs(x)<.5,abs(x)>abs(y),np.maximum(x,y)>.4)[i]
    return np.column_stack([rule(i,a[:,2*j],a[:,2*j+1]) for j,i in enumerate(indices)])

def fit(job):
    k,seed,mode,index=job
    indices=[index] if mode=='solo' else range(k)
    def truth(a):
        return evaluate(a,indices)
    rng=np.random.default_rng([14,k,seed])
    def data(n,scale=1):
        a=rng.uniform(-scale,scale,(n,2*k))
        q=rng.choice([-1.,1.],size=(n,k))
        return a,q,truth(a)
    params=[]
    for i,j in [(2*k,64),(64,64),(64+k,64),(64,k)]:
        params.extend([rng.normal(size=(i,j))/np.sqrt(i),np.zeros(j)])
    A,a,B,b,C,c,D,d=params
    def encode(X):
        h=np.tanh(X@A+a)
        return h,np.tanh(h@B+b)
    def decode(z,q,raw=False):
        logits=np.tanh(np.column_stack((z,q))@C+c)@D+d
        return logits if raw else logits>0
    m=[np.zeros_like(w) for w in params]
    v=[np.zeros_like(w) for w in params]
    for t in range(1,2501):
        X,q,y=data(256)
        h,z=encode(X)
        u=np.column_stack((z,q))
        g=np.tanh(u@C+c)
        e=(1/(1+np.exp(-(g@D+d)))-(y==(q>0)))/len(X)
        f=(e@D.T)*(1-g*g)
        r=(f@C[:64].T)*(1-z*z)
        s=(r@B.T)*(1-h*h)
        grads=[X.T@s,s.sum(0),h.T@r,r.sum(0),u.T@f,f.sum(0),g.T@e,e.sum(0)]
        for w,M,V,G in zip(params,m,v,grads):
            M*=.9
            M+=.1*G
            V*=.999
            V+=.001*G**2
            w-=.005*(M/(1-.9**t))/(np.sqrt(V/(1-.999**t))+1e-8)
    return encode,decode,data,rng

def run(job):
    k,seed,mode,index=job
    indices=[index] if mode=='solo' else range(k)
    def truth(a):
        return evaluate(a,indices)
    encode,decode,data,rng=fit(job)
    train,_,labels=data(8192)
    H=encode(train)[1]
    n=2048
    X,q,y=data(n)
    z=encode(X)[1]
    base=decode(z,q)
    target=y==(q>0)
    pool,_,L=data(16384,1 if mode=='scala' else 1.5)
    rows=[]
    for j in range(k):
        mask=labels[:,j]
        direction=H[mask].mean(0)-H[~mask].mean(0)
        if mode=='ridge':
            centered=H-H.mean(0)
            direction=np.linalg.solve(centered.T@centered+np.eye(64),centered.T@mask)
        direction/=np.linalg.norm(direction)
        def donor(opposite):
            ids=np.empty(n,int)
            for bit in [True,False]:
                pick=y[:,j]==bit
                ids[pick]=rng.choice(np.flatnonzero(L[:,j]==(bit^opposite)),pick.sum())
            return pool[ids]
        Y=donor(True)
        S=donor(False)
        zd=encode(Y)[1]
        delta=((zd-z)@direction)[:,None]
        step=delta*direction
        noise=rng.normal(size=z.shape)
        noise*=delta/np.linalg.norm(noise,axis=1,keepdims=True)
        assert np.allclose(np.linalg.norm(noise,axis=1),abs(delta[:,0]))
        out=decode(z+step,q)
        same=decode(z+(((encode(S)[1]-z)@direction)[:,None]*direction),q)
        ref=X.copy()
        ref[:,2*j:2*j+2]=Y[:,2*j:2*j+2]
        goal=~target[:,j]
        assert np.array_equal(truth(ref)[:,j]==(q[:,j]>0),goal)
        assert np.array_equal(truth(Y)[:,j]==(-q[:,j]>0),~goal)
        good=out[:,j]==goal
        changed=np.delete(out!=base,j,axis=1)
        rows.append([k,seed,names[indices[j]]]+[round(100*np.mean(val),6) for val in (
            base[:,j]==target[:,j],decode(zd,-q)[:,j]==~goal,good,
            decode(z+noise,q)[:,j]==goal,decode(encode(ref)[1],q)[:,j]==goal,
            same[:,j]!=base[:,j],changed if k>1 else [0],good&~changed.any(1))])
    return rows

if __name__=='__main__':
    import sys
    extra='--extra' in sys.argv
    jobs=([(8,s,m,0) for m in ['scala','ridge'] for s in range(12)] +
          [(1,s,'solo',i) for i in range(8) for s in range(12)]) if extra else [
          (k,s,'base',0) for k in (1,2,4,8) for s in range(12)]
    path='dati/14-controllo.csv' if extra else 'dati/14.csv'
    with Pool(6) as workers,open(path,'w',newline='') as file:
        writer=csv.writer(file,lineterminator='\n')
        writer.writerow((['modo'] if extra else [])+'k seed relazione base donatore trapianto casuale ingresso stesso collaterali netto'.split())
        for job,rows in zip(jobs,workers.imap(run,jobs)):
            writer.writerows([([job[2]] if extra else [])+row for row in rows])
            file.flush()
            print(job,flush=True)
