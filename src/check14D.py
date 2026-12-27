"""Exploratory diagnostics after the primary experiment. No network retraining."""
import importlib
exp=importlib.import_module('14D')
np=exp.np
from collections import Counter

counts=Counter()
for seed in range(12):
    rng=np.random.default_rng([14040,seed])
    X=rng.uniform(-1,1,(8192,16))
    labels=exp.net.evaluate(X,range(8))
    # A global sum and a parity rule both involve three variables.
    labels=np.column_stack((labels,X[:,:3].sum(1)>0,(X[:,:3]>0).sum(1)%2==1))
    perm=rng.permutation(16)
    found=exp.discover(X[:,perm],labels)
    for j,key in enumerate(exp.net.names+['Somma3','Parita3']):
        true=({2*j} if j==5 else {2*j,2*j+1}) if j<8 else {0,1,2}
        counts[key]+=int(set(perm[found[j]])==true)
print('Exact input sets out of 12 per rule:',dict(counts))
