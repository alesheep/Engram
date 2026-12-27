"""Hierarchical parity and transfer. Run from repository root with NumPy."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import csv
from multiprocessing import Pool
import numpy as np

def parity(x):
    return 2*((x>0).sum(axis=1)%2)-1

def init(rng,n,width):
    return [rng.normal(size=(n,width))/np.sqrt(n),rng.normal(0,.15,width),
            rng.normal(size=width)/np.sqrt(width),np.zeros(1)]

def forward(x,p,shape='tree',tape=None,patch=None):
    """The same p is used at every node. The tape is in postorder."""
    A,b,c,d=p
    def visit(lo,hi):
        if hi-lo==1:
            return x[:,lo],None
        if patch is not None and lo==0 and hi==2:
            return patch,None
        if shape=='flat':
            z=x
            children=[]
        else:
            mid=lo+(hi-lo+1)//2
            if shape=='chain':
                mid=hi-1
            if shape=='5+3' and hi-lo==8:
                mid=5
            l,i=visit(lo,mid)
            r,j=visit(mid,hi)
            z=np.column_stack((l,r))
            children=[i,j]
        hidden=np.tanh(z@A+b)
        y=np.tanh(hidden@c+d)
        if tape is not None:
            tape.append((z,hidden,y,children))
            return y,len(tape)-1
        return y,None
    return visit(0,x.shape[1])[0]

def gradient(x,p,shape,target=parity):
    tape=[]
    out=forward(x,p,shape,tape)
    errors=[None]*len(tape)
    errors[-1]=(out-target(x))/len(x)
    g=[np.zeros_like(w) for w in p]
    for k in reversed(range(len(tape))):
        z,h,y,children=tape[k]
        e=errors[k]*(1-y*y)
        f=e[:,None]*p[2]*(1-h*h)
        g[0]+=z.T@f
        g[1]+=f.sum(0)
        g[2]+=h.T@e
        g[3]+=e.sum()
        for col,i in enumerate(children):
            if i is not None:
                errors[i]=f@p[0][col]
    return g

def train(seed,n,shape='tree'):
    rng=np.random.default_rng([1405,seed,n])
    prng=np.random.default_rng([14051,seed,n])
    p=init(prng,n,{3:10,4:8,8:5}[n]) if shape=='flat' else init(prng,2,12)
    start=[w.copy() for w in p]
    batches=(rng.uniform(-1,1,(128,n or (3 if t%2 else 4))) for t in range(1,1601))
    optimize(p,shape,batches)
    return p,start

def optimize(p,shape,batches,target=parity):
    m=[np.zeros_like(w) for w in p]
    v=[np.zeros_like(w) for w in p]
    for t,x in enumerate(batches,1):
        grads=gradient(x,p,shape,target)
        for w,M,V,G in zip(p,m,v,grads):
            M*=.9
            M+=.1*G
            V*=.999
            V+=.001*G**2
            w-=.01*(M/(1-.9**t))/(np.sqrt(V/(1-.999**t))+1e-8)

def groups(x,p):
    return np.column_stack([forward(a,p) if p is not None else parity(a)
                            for a in np.split(x,2,axis=1)])

def transfer(support,test,p):
    def design(x):
        features=x if p=='raw' else groups(x,p)
        return np.column_stack((features,np.ones(len(x))))
    def goal(x):
        return (groups(x,None)>0).all(axis=1)
    X=design(support)
    reg=np.eye(X.shape[1])
    reg[-1,-1]=0
    w=np.linalg.solve(X.T@X+reg,X.T@(2*goal(support)-1))
    out=design(test)@w>0
    y=goal(test)
    return (out[y].mean()+(~out[~y]).mean())/2

def run(seed):
    rng=np.random.default_rng([14052,seed])
    x=rng.uniform(-1,1,(8192,8))
    def accuracy(p,n,shape='tree'):
        return ((forward(x[:,:n],p,shape)>0)==(parity(x[:,:n])>0)).mean()
    row={}
    for n in (3,4,8):
        for shape in ('tree','flat'):
            row[shape+str(n)]=accuracy(train(seed,n,shape)[0],n,shape)
    p,start=train(seed,0)
    for n in (2,3,4,8):
        row['mix'+str(n)]=accuracy(p,n)
    row['initial8']=accuracy(start,8)
    row['split8']=accuracy(p,8,'5+3')
    row['chain8']=accuracy(p,8,'chain')
    base=forward(x,p)>0
    truth=parity(x)>0
    for flip in (True,False):
        donor=rng.uniform(-1,1,(len(x),2))
        mismatch=parity(donor)!=parity(x[:,:2])
        donor[mismatch!=flip,0]*=-1
        counter=x.copy()
        counter[:,:2]=donor
        expected=truth^flip
        assert np.array_equal(parity(counter)>0,expected)
        out=forward(x,p,patch=forward(donor,p))>0
        assert np.array_equal(out,forward(counter,p)>0)
        if flip:
            row['patch']=(out==expected).mean()
            row['flip_correct']=(out==expected)[base==truth].mean()
        else:
            row['same_change']=(out!=base).mean()
    support=rng.uniform(-1,1,(64,8))
    for label,model in [('learned',p),('random',start),('raw','raw'),('oracle',None)]:
        row['and_'+label]=transfer(support,x,model)
    return dict(seed=seed,**{k:round(float(v)*100,6) for k,v in row.items()})

if __name__=='__main__':
    with Pool(6) as pool:
        rows=pool.map(run,range(24))
    with open('dati/14E.csv','w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
