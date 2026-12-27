"""Exploratory curriculum test with new seeds and paired minibatches."""
import csv,importlib
from multiprocessing import Pool
e=importlib.import_module('14E')
np=e.np

def run(seed):
    rng=np.random.default_rng([14054,seed])
    x=rng.uniform(-1,1,(8192,8))
    support=rng.uniform(-1,1,(64,8))
    initial=e.init(np.random.default_rng([14051,seed,0]),2,12)
    rows=[]
    for short in (False,True):
        sizes=([2]*400+[3]*600+[4]*600) if short else [3]*800+[4]*800
        batches=[rng.uniform(-1,1,(128,n)) for n in sizes]
        mix=rng.permutation(1600) if short else np.arange(1600).reshape(2,800).T.ravel()
        assert sorted(mix)==list(range(1600))
        for mode,order in [('misto',mix),('blocchi',range(1600))]:
            p=[w.copy() for w in initial]
            e.optimize(p,'tree',(batches[i] for i in order))
            scores=[((e.forward(x[:,:n],p)>0)==(e.parity(x[:,:n])>0)).mean() for n in [2,3,4,8]]
            scores.append(e.transfer(support,x,p))
            rows.append([seed,int(short),mode,*np.round(100*np.array(scores),6)])
    return rows

if __name__=='__main__':
    with Pool(6) as pool:
        results=pool.map(run,range(24,48))
    with open('dati/14E-ordine.csv','w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('seed coppie ordine n2 n3 n4 n8 and_learned'.split())
        for rows in results:
            writer.writerows(rows)
