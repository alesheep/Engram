"""Exploratory controls chosen after the primary results. Use the same trained models."""
import importlib
from multiprocessing import Pool
E=importlib.import_module('18')
np=E.np

def inspect(args):
    s,models=args
    x,y,z,t=E.S.task(s)
    r=np.random.default_rng(s)
    c=r.uniform(-.45,.45,2)
    h=r.uniform(.20,.38,2)
    assert np.array_equal(t,(abs(z-c)<h).all(1))
    rows=[]
    for name in ('original','outer'):
        if name=='outer':
            c=np.where(c<0,-1,1)*np.random.default_rng([1810,s]).uniform(.46,.61,2)
            y=(abs(x-c)<h).all(1)
            t=(abs(z-c)<h).all(1)
        center=x[y].mean(0) if y.any() else np.zeros(2)
        def record(method,g):
            rows.append(dict(task=s,setting=name,method=method,balanced=E.balanced(g,t),
                             sensitivity=100*g[t].mean(),specificity=100*(~g[~t]).mean(),
                             precision=100*t[g].mean() if g.any() else 0,
                             prevalence=100*t.mean(),predicted=100*g.mean()))
        record('central',(abs(z)<.55).all(1))
        record('centroid',(abs(z-center)<.29).all(1))
        record('wide',(abs(z-center)<.38).all(1))
        for seed,q in models.items():
            code=E.encode(q,x[None],y[None])
            record(str(seed),E.decode(q,code,z[None])[0]>0)
    return rows

def report(models):
    with Pool(5) as pool:
        rows=sum(pool.map(inspect,[(s,models) for s in range(5100,5200)]),[])
    E.save('extra',rows)
    for name in ('original','outer'):
        for method in ('central','centroid','wide','net'):
            rr=[r for r in rows if r['setting']==name and (r['method'].isdigit() if method=='net' else r['method']==method)]
            print(name,method,np.mean([[r[k] for k in ('balanced','sensitivity','specificity','precision','prevalence','predicted')] for r in rr],0).round(3))

if __name__=='__main__':
    with Pool(3) as pool:
        models=dict(zip(E.SEEDS,pool.map(E.train,[(s,False) for s in E.SEEDS])))
    report(models)
