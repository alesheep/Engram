"""Recreate and verify the 24 mixed cells for the offline viewer."""
import csv,importlib,json
from multiprocessing import Pool
from pathlib import Path
e=importlib.import_module('14E')

def export(seed):
    p,_=e.train(seed,0)
    x=e.np.random.default_rng([14052,seed]).uniform(-1,1,(8192,8))
    test=round(100*float(((e.forward(x,p)>0)==(e.parity(x)>0)).mean()),6)
    return [w.tolist() for w in p],test

if __name__=='__main__':
    with Pool(6) as pool:
        results=pool.map(export,range(24))
    with open('dati/14E.csv') as f:
        scores=[float(row['mix8']) for row in csv.DictReader(f)]
    assert [s for _,s in results]==scores
    Path('dati/14E-pesi.json').write_text(json.dumps([p for p,_ in results])+'\n')
