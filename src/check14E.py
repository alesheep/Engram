"""Finite differences, parity and shape checks."""
import importlib
e=importlib.import_module('14E')
np=e.np
rng=np.random.default_rng(14053)
assert e.parity(np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[1,1,1]])).tolist()==[-1,1,-1,1]
for n in (3,4,8):
    x=rng.uniform(-1,1,(23,n))
    for shape in ('tree','flat'):
        p=e.init(rng,2,12) if shape=='tree' else e.init(rng,n,{3:10,4:8,8:5}[n])
        g=e.gradient(x,p,shape)
        def loss():
            return .5*np.mean((e.forward(x,p,shape)-e.parity(x))**2)
        err=[]
        for w,grad in zip(p,g):
            for idx in np.ndindex(w.shape):
                old=w[idx]
                w[idx]=old+1e-5
                a=loss()
                w[idx]=old-1e-5
                b=loss()
                w[idx]=old
                err.append(abs((a-b)/2e-5-grad[idx]))
        print(n,shape,len(err),max(err))
        assert max(err)<1e-7
