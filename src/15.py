"""ENGRAM 15. Run from repository root with Python and NumPy."""
import csv,importlib,json
from pathlib import Path
from multiprocessing import Pool
f=importlib.import_module('14F')
e,np=f.e,f.np
methods=('base','casuale','incertezza','errore')
path=Path('dati/15-pesi.json')

def observe(seed):
    p=f.recover(seed)
    rng=np.random.default_rng([1501,seed])
    x=rng.uniform(-1,1,(16384,2))
    y=e.parity(x)
    out=e.forward(x,p)
    order=rng.permutation(len(x))
    batches=rng.integers(0,1024,(256,128))
    def select(priority):
        take=np.argsort(-priority,kind='stable')[:512]
        rest=order[~np.isin(order,take)][:512]
        return np.concatenate([take,rest])
    archives={'casuale':order[:1024],'incertezza':select(-abs(out)),
              'errore':select(abs(out-y))}
    record={'seed':seed,'base':f.pack(p),'delta':{}}
    diagnostics={}
    for name,ids in archives.items():
        assert len(np.unique(ids))==1024
        selected=x[ids]
        w=[a.copy() for a in p]
        m=[np.zeros_like(a) for a in w]
        v=[np.zeros_like(a) for a in w]
        for t,idx in enumerate(batches,1):
            grads=e.gradient(selected[idx],w,'tree')
            for a,M,V,g in zip(w,m,v,grads):
                M*=.9
                M+=.1*g
                V*=.999
                V+=.001*g*g
                a-=.003*(M/(1-.9**t))/(np.sqrt(V/(1-.999**t))+1e-8)
        record['delta'][name]=f.pack([b-a for a,b in zip(p,w)])
        diagnostics[name]=[int((abs(selected).min(1)<.1).sum()),
                           int(((out[ids]>0)!=(y[ids]>0)).sum())]
    return record,diagnostics

def restore(record,name):
    p=f.unpack(record['base'])
    if name=='base':
        return p
    return [a+b for a,b in zip(p,f.unpack(record['delta'][name]))]

def test(seed):
    rng=np.random.default_rng([1502,seed])
    x=rng.uniform(-1,1,(2048,256))
    return {'n2':x[:,:2],'n4':rng.uniform(-1,1,(4096,4)),'n8':x[:,:8],
            'n32':x[:,:32],'n256':x,'margine':np.where(x>0,1.,-1.)*np.maximum(abs(x),.1)}

def run(seed):
    record,diag=observe(seed)
    inputs=test(seed)
    rows=[]
    responses={}
    for name in methods:
        w=restore(record,name)
        predictions={k:f.predict(x,w) for k,x in inputs.items()}
        responses[name]=predictions
        scores=[f.score(predictions[k],e.parity(x)>0) for k,x in inputs.items()]
        correct=e.parity(inputs['n8'])>0
        old=responses['base']['n8']==correct
        new=predictions['n8']==correct
        rows.append([seed,name,*diag.get(name,['','']),*scores,int((old&~new).sum()),int((~old&new).sum())])
    return record,rows,responses

def verify(job):
    record,reference=job
    inputs=test(record['seed'])
    for name in methods:
        for mode in ([name,'base'] if name!='base' else ['base']):
            w=restore(record,mode)
            for k,x in inputs.items():
                assert np.array_equal(f.predict(x,w),reference[mode][k])
    return True

if __name__=='__main__':
    with Pool(6) as pool:
        results=pool.map(run,range(24,48))
        path.write_text(json.dumps([r[0] for r in results])+'\n')
        saved=json.loads(path.read_text())
        assert len(saved)==24
        assert all(pool.map(verify,[(s,r[2]) for s,r in zip(saved,results)]))
    with open('dati/15.csv','w',newline='') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow('seed metodo vicini errori n2 n4 n8 n32 n256 margine persi recuperati'.split())
        for _,rows,_ in results:
            w.writerows(rows)
