"""Exploratory error propagation, after the registered test. New input draws."""
import importlib
from multiprocessing import Pool
f=importlib.import_module('14F')
np=f.np

def run(seed):
    p=f.recover(seed)
    rng=np.random.default_rng([14063,seed])
    # Independent estimate of pair error for the analytical prediction.
    x=rng.uniform(-1,1,(65536,2))
    epsilon=(f.predict(x,p)!=(f.e.parity(x)>0)).mean()
    x=rng.uniform(-1,1,(2048,256))
    z=f.e.forward(x.reshape(-1,2),p).reshape(len(x),128)
    local=f.e.parity(x.reshape(-1,2)).reshape(len(x),128)
    truth=f.e.parity(x)>0
    base=f.predict(z,p)
    assert np.array_equal(base,f.predict(x,p))
    exact=f.e.parity(z)>0
    corrected=f.predict(np.abs(z)*local,p)
    return [seed,*np.round(100*np.array([epsilon,(1+(1-2*epsilon)**128)/2,
             (exact==truth).mean(),(base==truth).mean(),(base!=exact).mean(),
             (corrected==truth).mean()]),6)]

if __name__=='__main__':
    with Pool(6) as pool:
        rows=pool.map(run,range(24,48))
    f.write('diagnosi','seed errore_coppia previsione esatto_resto rete disaccordo correzione_oracolo',rows)
    print(np.mean(rows,axis=0))
