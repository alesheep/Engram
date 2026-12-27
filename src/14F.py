"""14F. Run from repository root with Python 3 and NumPy."""
import csv,importlib,json
from pathlib import Path
from multiprocessing import Pool
e=importlib.import_module('14E')
np=e.np
LENGTHS=(8,16,32,64,128,256)
DOSES=(0,1,10,40,100,400)

def read(name):
    with open('dati/'+name+'.csv') as f:
        return list(csv.DictReader(f))

def write(suffix,fields,rows):
    with open('dati/14F-'+suffix+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(rows)

def init(seed):
    return e.init(np.random.default_rng([14051,seed,0]),2,12)

def pack(p):
    return [w.tolist() for w in p]

def unpack(saved):
    return [np.asarray(w) for w in saved]

def predict(x,p):
    return e.forward(x,p)>0

def score(a,b):
    return round(100*float((a==b).mean()),6)

def twins(seed):
    rng=np.random.default_rng([14061,seed])
    original=init(seed)
    x=rng.uniform(-1,1,(4096,32))
    batches=[rng.uniform(-1,1,(128,3+i%2)) for i in range(1600)]
    changes=rng.permutation(1600)
    pairs=[rng.uniform(-1,1,(128,2)) for _ in range(400)]
    measurements=[]
    runs={}
    for dose in (*DOSES,'reverse','repeat'):
        schedule=batches.copy()
        for i in range(40 if isinstance(dose,str) else dose):
            schedule[changes[i]]=pairs[i]
        if dose=='reverse':
            schedule.reverse()
        p=[w.copy() for w in original]
        e.optimize(p,'tree',schedule)
        y=predict(x[:,:8],p)
        restored=unpack(json.loads(json.dumps(pack(p))))
        assert np.array_equal(y,predict(x[:,:8],restored))
        acc=[score(predict(x[:,:n],p),e.parity(x[:,:n])>0) for n in (2,8,32)]
        measurements.append([seed,dose,*acc])
        runs[dose]=(p,y,acc[1])
    comparisons=[]
    for name,i,j in [('identiche',40,'repeat'),('ordine',40,'reverse'),('dose',0,400)]:
        p,a,s=runs[i]
        q,b,t=runs[j]
        dist=np.sqrt(sum(np.sum((v-w)**2) for v,w in zip(p,q)))
        if name=='identiche':
            assert dist==0 and np.array_equal(a,b)
        comparisons.append([seed,name,score(a,~b),round(t-s,6),round(dist,8)])
    return measurements,comparisons,[pack(runs[k][0]) for k in (40,'reverse')]

def run_twins():
    with Pool(6) as pool:
        out=pool.map(twins,range(48,72))
    write('dosi','seed batch n2 n8 n32',[r for a,_,_ in out for r in a])
    write('copie','seed confronto disaccordo delta_accuratezza distanza',[r for _,a,_ in out for r in a])
    Path('dati/14F-copie.json').write_text(json.dumps([p for _,_,p in out])+'\n')

def recover(seed):
    if seed<24:
        p=unpack(json.loads(Path('dati/14E-pesi.json').read_text())[seed])
        x=np.random.default_rng([14052,seed]).uniform(-1,1,(8192,8))
        ref=read('14E')[seed]['mix8']
    else:
        rng=np.random.default_rng([14054,seed])
        x=rng.uniform(-1,1,(8192,8))
        rng.uniform(-1,1,(64,8))
        for n in [3]*800+[4]*800:
            rng.uniform(-1,1,(128,n))
        p=init(seed)
        batches=(rng.uniform(-1,1,(128,n)) for n in [2]*400+[3]*600+[4]*600)
        e.optimize(p,'tree',batches)
        ref=next(r['n8'] for r in read('14E-ordine') if int(r['seed'])==seed
                 and r['coppie']=='1' and r['ordine']=='blocchi')
    assert abs(score(predict(x,p),e.parity(x)>0)-float(ref))<.000002
    return p

def balanced(rng,m,n,hard=False):
    x=-rng.random((m,n))
    # Half of rows have at least one positive. Signs have random positions.
    k=np.ones(m//2,int) if hard else rng.integers(1,n+1,m//2)
    indices=rng.random((m//2,n)).argsort(axis=1)
    x[:m//2]*=np.where(indices<k[:,None],-1,1)
    rng.shuffle(x)
    return x

def any_positive(x):
    return 2*(x>0).any(axis=1)-1

def scale(seed):
    p=recover(seed)
    rng=np.random.default_rng([14062,seed])
    x=rng.uniform(-1,1,(2048,256))
    bounded=np.where(x>0,1.,-1.)*np.maximum(abs(x),.1)
    assert np.array_equal(x>0,bounded>0)
    rows=[]
    for n in LENGTHS:
        truth=e.parity(x[:,:n])>0
        rows.append([seed,'originali' if seed<24 else 'assistite',n,
                     score(predict(x[:,:n],p),truth),score(predict(bounded[:,:n],p),truth)])
    tests=[]
    if seed>=24:
        q=init(seed)
        batches=(balanced(rng,128,n) for n in [2]*400+[3]*600+[4]*600)
        e.optimize(q,'tree',batches,any_positive)
        for n in LENGTHS:
            for hard in [False,True]:
                z=balanced(rng,2048,n,hard)
                y=any_positive(z)>0
                assert y.sum()==1024
                for name,model in [('parita',p),('OR',q)]:
                    a=predict(z,model)
                    tests.append([seed,n,int(hard),name,score(a,y),score(a[y],y[y]),score(a[~y],y[~y])])
    return rows,tests

def run_scale():
    with Pool(6) as pool:
        out=pool.map(scale,range(48))
    write('scala','seed gruppo n accuratezza margine',[r for a,_ in out for r in a])
    write('or','seed n singolo modello accuratezza sensibilita specificita',[r for _,a in out for r in a])

if __name__=='__main__':
    run_twins()
    run_scale()
