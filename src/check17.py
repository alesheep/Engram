"""Audit CSV coverage and reconstruct the tests of ENGRAM 17."""
import csv,math,statistics as st
from itertools import product

def read(block,keys,expected):
    with open('dati/17'+block+'.csv') as stream:
        rows=list(csv.DictReader(stream))
    data={tuple(r[k] for k in keys.split()):r for r in rows}
    assert len(rows)==len(data) and set(data)==set(product(*expected))
    assert all(r['block']==block for r in rows)
    return data

def mean(a,key):
    return st.mean(float(r[key]) for r in a)

def report(a):
    for r in a:
        inner=[float(r['r'+str(i+1)]) for i in range(int(r['day']))]
        h=float(r['harm'])
        assert abs(st.mean(inner)-float(r['mean']))<1e-6
        for keys in ('edge far','seen future_regions future_rest','fix loss'):
            assert abs(sum(float(r[k]) for k in keys.split())-h)<1e-6
        assert int(r['ok'])==(min(inner)>=90 and h<=.5)
    print(sum(int(r['ok']) for r in a),*[round(mean(a,k),4) for k in 'mean harm edge far seen future_regions future_rest'.split()])
    return sum(int(r['ok']) for r in a),mean(a,'mean')

seeds=list(map(str,range(3000,3024)))
methods='pseudo box shuffle vote11 vote12 dense12'.split()
A=read('A','seed method',[seeds,methods])
counts={}
for m in methods:
    print('A',m,end=' ')
    counts[m]=report([A[s,m] for s in seeds])[0]
print('A pass',min(counts['box'],counts['dense12'])>=18)
seeds=list(map(str,range(3100,3124)))
days=list('12345')
methods=['free','support','known']
B=read('B','seed day method',[seeds,days,methods])
passed=True
for d in days:
    group={}
    for m in methods:
        print('B',d,m,end=' ')
        group[m]=report([B[s,d,m] for s in seeds])
    if d in '12':
        passed &= group['support'][0]-group['free'][0]>=6 and group['support'][1]>=group['free'][1]-1
print('B pass',passed)
seeds=list(map(str,range(3300,3400)))
shapes=['rectangle','ellipse']
methods='k1 k3 k5 k21 raw local box shared shuffle'.split()
C=read('C','seed shape method',[seeds,shapes,methods])
for shape in shapes:
    for s in seeds:
        assert len({C[s,shape,m]['positives'] for m in methods})==1
    scores={}
    for m in methods:
        rows=[C[s,shape,m] for s in seeds]
        scores[m]=[float(r['balanced']) for r in rows]
        assert all(abs((float(r['sensitivity'])+float(r['specificity']))/2-float(r['balanced']))<1e-6 for r in rows)
        print(shape,m,*[round(mean(rows,k),4) for k in ('balanced','sensitivity','specificity')])
    best=max(methods[:4],key=lambda k:st.mean(scores[k]))
    gains=[]
    for m in (best,'raw','box','local'):
        d=[a-b for a,b in zip(scores['shared'],scores[m])]
        avg=st.mean(d)
        h=1.984217*st.stdev(d)/math.sqrt(len(d))
        print('shared minus',m,*(round(x,4) for x in (avg,avg-h,avg+h)))
        gains.append(avg)
    if shape=='rectangle':print('C pass',min(gains[:2])>=5)
