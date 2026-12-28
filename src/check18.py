"""Audit ENGRAM 18. Average replicas within task before paired intervals."""
import csv
from itertools import product
from statistics import mean,stdev


def load(name,keys,*axes):
    with open('dati/18'+name+'.csv') as stream:
        rows=list(csv.DictReader(stream))
    data={tuple(r[k] for k in keys.split()):r for r in rows}
    assert len(rows)==len(data) and set(data)==set(product(*axes))
    return data


def delta(x,y):
    d=[a-b for a,b in zip(x,y,strict=True)]
    m=mean(d)
    h=1.984217*stdev(d)/10
    print(*(round(v,5) for v in (m,m-h,m+h)))
    return m,m-h


def nums(start,n=100):
    return list(map(str,range(start,start+n)))


T,U,R=nums(5100),nums(5200),nums(5000,3)
shapes=['rectangle','ellipse']
modes=['natural','2','5','10']
fractions=['0.25','0.5','0.75']
ref=load('ref','task shape',T,shapes)
A=load('A','task shape seed',T,shapes,R)
B=load('B','task seed setting',T,R,modes)
C=load('C','task seed alpha',U,R,fractions)
for table,keys in [(ref,'k1 k3 k5 k21 geo raw'),(A,'full shuffle'),(B,'full blind replace'),(C,'both latent nearest output')]:
    assert all(0<=float(row[k])<=100 for row in table.values() for k in keys.split())
for shape in shapes:
    scores={k:[float(ref[t,shape][k]) for t in T] for k in 'k1 k3 k5 k21 geo raw'.split()}
    for k in ('full','shuffle'):
        scores[k]=[mean(float(A[t,shape,r][k]) for r in R) for t in T]
    print(shape,{k:round(mean(v),4) for k,v in scores.items()})
    print('replicas',[round(mean(float(A[t,shape,r]['full']) for t in T),4) for r in R])
    best=max(['k1','k3','k5','k21'],key=lambda k:mean(scores[k]))
    results=[delta(scores['full'],scores[k]) for k in (best,'raw','geo')]
    if shape=='rectangle':
        assert all(B[t,r,'natural']['full']==A[t,shape,r]['full'] for t in T for r in R)
        print('A pass',all(m>=5 and lo>0 for m,lo in results[:2]))
for mode in modes:
    full,blind,noise=[[mean(float(B[t,r,mode][k]) for r in R) for t in T] for k in ('full','blind','replace')]
    print(mode,mean(full),mean(blind),mean(noise))
    m,lo=delta(full,blind)
    delta(full,noise)
    if mode=='natural':print('B pass',m>=2 and lo>0)
for t,r in product(U,R):
    assert len({C[t,r,f]['both'] for f in fractions})==1
    assert all(int(C[t,r,f]['discordant'])>0 for f in fractions)
for frac in [[f] for f in fractions]+[fractions]:
    both,latent,near,out=[[mean(float(C[t,r,f][k]) for r,f in product(R,frac)) for t in U]
                          for k in ('both','latent','nearest','output')]
    print(frac,*[round(mean(a),5) for a in (both,latent,near,out)])
m,lo=delta(latent,near)
delta(latent,out)
print('C pass',mean(both)>=75 and m>=5 and lo>0)
print('order changes',sum(int(C[t,r,'0.5']['order_changes']) for t,r in product(U,R)),
      'max delta',max(float(row['max_code_delta']) for row in C.values()))
