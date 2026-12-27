"""Exploratory gate on an independent validation set with 8 inputs."""
import importlib,json,csv,statistics as st,math
from multiprocessing import Pool
m=importlib.import_module('15')
np=m.np

def run(record):
    seed=record['seed']
    rng=np.random.default_rng([1503,seed])
    val=rng.uniform(-1,1,(2048,8))
    def score(p,x):
        return m.f.score(m.f.predict(x,p),m.e.parity(x)>0)
    base=m.restore(record,'base')
    candidates=[('base',0,base)]
    for intensity in (1/16,1/4,1):
        for method in m.methods[1:]:
            p=[a+intensity*b for a,b in zip(base,m.f.unpack(record['delta'][method]))]
            candidates.append((method,intensity,p))
    method,intensity,p=max(candidates,key=lambda item:score(item[2],val))
    x=rng.uniform(-1,1,(2048,256))
    return [seed,method,intensity,score(base,val),score(p,val),score(base,x[:,:8]),score(p,x[:,:8]),score(base,x),score(p,x)]

if __name__=='__main__':
    with Pool(6) as pool:
        rows=pool.map(run,json.loads(m.path.read_text()))
    with open('dati/15-controllo.csv','w',newline='') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow('seed metodo intensita val_base val_scelta base8 scelta8 base256 scelta256'.split())
        w.writerows(rows)
    print('base retained',sum(r[1]=='base' for r in rows))
    for j in (5,7):
        d=[r[j+1]-r[j] for r in rows]
        print(np.mean([r[j:j+2] for r in rows],axis=0),st.mean(d),2.068658*st.stdev(d)/math.sqrt(24))
