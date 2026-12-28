
import sys, importlib
from multiprocessing import Pool
sys.path.insert(0,'src')
m=importlib.import_module('15')
np,e,f=m.np,m.e,m.f
from scipy.spatial import cKDTree

def fresh(seed):
    r=np.random.default_rng([14054,seed])
    r.uniform(-1,1,(8192,8))
    r.uniform(-1,1,(64,8))
    for n in [3]*800+[4]*800:
        r.uniform(-1,1,(128,n))
    p=f.init(seed)
    e.optimize(p,'tree',(r.uniform(-1,1,(128,n)) for n in [2]*400+[3]*600+[4]*600))
    return p


def region(s,t):
    r=np.random.default_rng([51000,s,t])
    while True:
        c=r.uniform(-.5,.5,2)
        h=r.uniform(.2,.35)
        r.uniform(0,np.pi)
        r.uniform(0,6.3,2)
        r.uniform(-.6,.6,2)
        inside=lambda x:abs(x-c).max(1)<h
        x=r.uniform(-1,1,(100000,2))
        if .35<(e.parity(x[inside(x)])>0).mean()<.65:return inside

def apply(q,x):
    A,a,B,b,c,d=q
    return np.tanh(np.tanh(x@A+a)@B+b)@c+d[0]>0

def train(x,y,s,init=None,h=16):
    r=np.random.default_rng([54000,s])
    q=init or [r.normal(0,2,(2,h)),r.uniform(-2,2,h),r.normal(0,.7,(h,h)),r.normal(0,.5,h),r.normal(0,.3,h),np.zeros(1)]
    q=[w.copy() for w in q]
    M=[0*w for w in q]
    V=[0*w for w in q]
    for t in range(1,3001):
        i=r.integers(0,len(x),128)
        X=x[i]
        A,a,B,b,c,d=q
        u=np.tanh(X@A+a)
        v=np.tanh(u@B+b)
        g=(1/(1+np.exp(-(v@c+d[0])))-y[i])/128
        gv=g[:,None]*c*(1-v*v)
        gu=(gv@B.T)*(1-u*u)
        for j,G in enumerate([X.T@gu,gu.sum(0),u.T@gv,gv.sum(0),v.T@g,np.array([g.sum()])]):
            M[j]=.9*M[j]+.1*G
            V[j]=.99*V[j]+.01*G*G
            q[j]=q[j]-(.02 if t<2100 else .005)*(M[j]/(1-.9**t))/(np.sqrt(V[j]/(1-.99**t))+1e-8)
    return q

def reload(q):
    data=b''.join(w.astype('<f4').tobytes() for w in q)
    assert len(data)==1348
    return [w.reshape(shape) for w,shape in zip(np.split(np.frombuffer(data,'<f4'),[32,48,304,320,336]),[(2,16),16,(16,16),16,16,1])]


import csv, subprocess, tempfile
from pathlib import Path

def rng(s,*t):
    return np.random.default_rng([160100,s,*t])

def boxes(s):
    r=rng(s,1)
    return np.column_stack([np.arange(5)*.4-.8+r.uniform(-.06,.06,5),r.uniform(-.55,.55,5)])

def masks(x,cs):
    return [(abs(x-c)<[.12,.32]).all(1) for c in cs]

def truth(x):
    return e.parity(x)>0

def predict(p,x):
    return e.forward(x,p)>0

def nearest(x,y,z):
    return y[cKDTree(x).query(z,21)[1]].sum(1)>=11

def measure(w,g,areas):
    out=~np.logical_or.reduce(areas)
    acc=[100*np.mean((w^g)[a]) for a in areas]
    harm=100*(g&~w)[out].mean()
    fix=100*(g&w)[out].mean()
    return dict(zip(['r'+str(i+1) for i in range(len(acc))],acc),harm=harm,fix=fix,
                loss=harm-fix,ok=int(min(acc)>=90 and harm<=.5))

def choose(x,y,q,mode,r):
    ids=r.permutation(len(x))
    if mode=='random': return ids[:2048]
    d=ids[y[ids]][:512]
    a=ids[~y[ids]][:len(d)]
    kept=np.r_[d,a]
    rest=ids[~np.isin(ids,kept)]
    if q is not None and mode=='select':
        A,b,B,c,C,d=q
        v=abs(np.tanh(np.tanh(x[rest]@A+b)@B+c)@C+d[0])
        edge=rest[np.argsort(v)[:512]]
        kept=np.r_[kept,edge]
        rest=rest[~np.isin(rest,edge)]
    return np.r_[kept,rest][:2048]

def cycles(s,p,block):
    cs=boxes(s)
    z=rng(s,2).uniform(-1,1,(100000,2))
    w=predict(p,z)^truth(z)
    regions=masks(z,cs)
    sector=((z[:,0]+1)/.4).astype(int)
    modes=['plain','pseudo','balance','real','separate','shuffle','knn'] if block=='C' else ['random','select','noedge']
    for mode in modes:
        q=None
        archive=[]
        for j in range(5):
            x=rng(s,3,j).uniform([-1+.4*j,-1],[-.6+.4*j,1],(2048 if block=='C' else 8192,2))
            labels=truth(x)^masks(x,[cs[j]])[0]
            r=rng(s,4,j)
            if mode=='shuffle': labels=r.permutation(labels)
            y=labels^predict(p,x)
            if block=='D':
                ids=choose(x,y,q,mode,rng(s,5,j))
                x,y=x[ids],y[ids]
            del labels
            if mode=='knn':
                if j:
                    x,y=np.vstack([oldx,x]),np.r_[oldy,y]
                    weights=np.r_[np.full(165,2048*j/165),np.ones(2048)]
                    ids=r.choice(len(x),165,replace=False,p=weights/weights.sum())
                else: ids=r.permutation(len(x))[:165]
                oldx,oldy=x[ids].astype('f'),y[ids]
                g=nearest(oldx,oldy,z)
            else:
                if mode=='real':
                    archive.append((x,y))
                    if j:
                        u,v=map(np.concatenate,zip(*archive[:-1]))
                        i=r.choice(len(u),2048,replace=False)
                        x,y=np.vstack([x,u[i]]),np.r_[y,v[i]]
                        del u,v
                if j and mode not in ('plain','real','separate'):
                    u=r.uniform([-1,-1],[-1+.4*j,1],(16384 if mode=='balance' else 2048,2))
                    v=apply(q,u)
                    if mode=='balance':
                        i=np.r_[np.where(v)[0][:1024],np.where(~v)[0][:1024]]
                        i=np.r_[i,np.setdiff1d(np.arange(len(u)),i)[:2048-len(i)]]
                        u,v=u[i],v[i]
                    x,y=np.vstack([x,u]),np.r_[y,v]
                    del u,v
                q=reload(train(x,y,100*s+j,None if q is None or mode=='separate' else [a.astype(float) for a in q]))
                if mode=='separate':
                    archive.append(q)
                    g=np.zeros(len(z),bool)
                    for k,net in enumerate(archive):
                        g[sector==k]=apply(net,z[sector==k])
                else:g=apply(q,z)
            del x,y
            yield dict(block=block,seed=s,method=mode,day=j+1,**measure(w,g,regions[:j+1]))

def job(args):
    block,s=args
    p=fresh(s)
    return list(cycles(s,p,block) if block in 'CD' else experiments(s,p,block))

def execute(block,lo):
    with Pool(8) as pool:
        rows=sum(pool.map(job,[(block,s) for s in range(lo,lo+24)],chunksize=1),[])
    with open('dati/16'+block+'.csv','w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(dict.fromkeys(k for row in rows for k in row)),lineterminator='\n')
        writer.writeheader()
        writer.writerows({k:round(float(v),6) if isinstance(v,float) else v for k,v in row.items()} for row in rows)
    print(block,len(rows),flush=True)

def restart(folder,s):
    p=fresh(s)
    z=rng(s,7).uniform(-1,1,(200000,2))
    base=predict(p,z)
    def twin(path):
        if path is None:return base.copy()
        q=np.fromfile(folder/path,'<f4')
        assert len(q)==337
        net=[w.reshape(shape) for w,shape in zip(np.split(q,[32,48,304,320,336]),[(2,16),16,(16,16),16,16,1])]
        return base^apply(net,z)
    np.save(folder/'output.npy',[twin(path) for path in ['a','b','b','a',None]])

def experiments(s,p,block):
    x=rng(s,6).uniform(-1,1,(8192,2))
    z=rng(s,7).uniform(-1,1,(200000 if block=='B' else 100000,2))
    w=truth(z)^predict(p,z)
    if block=='E':
        cs=boxes(s)[:1 if s<308 else 3]
        val=rng(s,8).uniform(-1,1,(20000,2))
        def flags(u):
            return predict(p,u)^truth(u)^np.logical_or.reduce(masks(u,cs))
        y=flags(x)
        v=flags(val)
        choice=reference='none'
        rows=[]
        for h in (4,16):
            for i in range(3):
                q=train(x,y,s*10+i,h=h)
                g=apply(q,val)
                recall=100*g[v].mean()
                false=100*g[~v].mean()
                selected=choice=='none' and recall>=90 and false<=.5
                if selected: choice=str(h)
                m=measure(w,apply(q,z),masks(z,cs))
                if reference=='none' and m['ok']:reference=str(h)
                rows.append(dict(block=block,seed=s,method=h,trial=i,recall=recall,false=false,selected=int(selected),**m))
        for row in rows:yield dict(row,choice=choice,reference=reference)
        return
    A=region(s,0)
    ax=A(x)
    a=A(z)
    base=predict(p,x)
    if block=='A':
        band=np.logical_or.reduce([A(z+[i,j])!=a for i in (-.04,0,.04) for j in (-.04,0,.04)])
        for name in ('base','gate','neighbors','direct','plastic','scratch','shuffle','oracle'):
            def fit(mask):
                y=truth(x)^mask
                if name=='base':return np.zeros(len(z),bool)
                if name=='oracle':return a
                if name=='neighbors':return nearest(x,y^base,z)
                if name=='direct':return nearest(x,y,z)^predict(p,z)
                if name in ('plastic','scratch'):
                    q=f.init(s) if name=='scratch' else [u.copy() for u in p]
                    r=rng(s,9)
                    e.optimize(q,'tree',(x[r.integers(0,len(x),128)] for _ in range(3000)),
                               target=lambda u:e.parity(u)*(1-2*(A(u) if mask.any() else np.zeros(len(u),bool))))
                    return predict(q,z)^predict(p,z)
                if name=='shuffle':y=rng(s,10).permutation(y)
                return apply(train(x,y^base,s),z)
            g=fit(ax)
            null=fit(np.zeros_like(ax)) if name not in ('oracle','shuffle') else np.zeros(len(z),bool)
            m=measure(w,g,[a])
            damage=100*(null&~w).mean()
            m['ok']*=int(damage<=.5)
            yield dict(block=block,seed=s,method=name,**m,border=100*(1-(w^g^a)[band].mean()),
                       nullharm=damage if name!='shuffle' else '',nullfix=100*(null&w).mean() if name!='shuffle' else '')
    else:
        u=rng(s,11).uniform(-1,1,(100000,2))
        for t in range(1,10000):
            B=region(s,t)
            if min((A(u)&~B(u)).mean(),(B(u)&~A(u)).mean())>=.01:break
        else:raise ValueError(s)
        b=B(z)
        for name in ('gate','shuffle'):
            models=[]
            for R in [A,B]:
                y=truth(x)^R(x)
                if name=='shuffle':y=rng(s,10).permutation(y)
                models.append(reload(train(x,y^base,s)))
            ga,gb=[apply(q,z) for q in models]
            check=''
            if name=='gate':
                with tempfile.TemporaryDirectory() as tmp:
                    folder=Path(tmp)
                    for key,q in zip('ab',models):
                        (folder/key).write_bytes(b''.join(v.tobytes() for v in q))
                    subprocess.run([sys.executable,__file__,'restart',tmp,str(s)],check=True)
                    check=int(np.array_equal(np.load(folder/'output.npy'),predict(p,z)^np.array([ga,gb,gb,ga,np.zeros_like(a)])))
            vals=[100*(1-(w^g^r)[area].mean()) for g,r in [(ga,a),(gb,b)] for area in [a&~b,b&~a]]
            ha,hb=[measure(w,g,[r])['harm'] for g,r in [(ga,a),(gb,b)]]
            yield dict(block=block,seed=s,method=name,tag=t,aa=vals[0],ab=vals[1],ba=vals[2],bb=vals[3],
                       harmA=ha,harmB=hb,restart=check,ok=int(min(vals)>=90 and max(ha,hb)<=.5 and check!=0))

if __name__=='__main__':
    if sys.argv[1:2]==['restart']:restart(Path(sys.argv[2]),int(sys.argv[3]))
    else:
        for block in (sys.argv[1:] or list('ABCDE')):
            execute(block,dict(A=200,B=248,C=224,D=272,E=296)[block])
