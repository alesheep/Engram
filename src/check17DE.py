"""Reconstruct registered endpoints from the 17D and 17E records."""
import csv
from collections import Counter
from itertools import product
from statistics import mean, stdev
from math import sqrt


def read(block,keys,axes):
    with open('dati/17'+block+'.csv') as stream:
        rows=list(csv.DictReader(stream))
    data={tuple(r[k] for k in keys.split()):r for r in rows}
    assert len(rows)==len(data) and set(data)==set(product(*axes))
    return data


def ci(d):
    m=mean(d)
    h=2.068658*stdev(d)/sqrt(len(d))
    return m,m-h,m+h


def delta(a,b):
    return ci([x-y for x,y in zip(a,b,strict=True)])


def avg(rows,k):
    return mean(float(r[k]) for r in rows)


days=list('12345')
seeds=list(map(str,range(3400,3424)))
costs=['1','4','16']
methods='local fixed pooled retrospective v11 v12 base'.split()
D=read('D','seed day cost method',[seeds,days,costs,methods])
for r in D.values():
    assert 1<=int(r['votes'])<=22
    assert abs(float(r['risk'])*200-int(r['missed'])-int(r['cost'])*int(r['damage']))<1e-6
for s in seeds:
    assert sorted(int(D[s,d,'1','local']['noise']) for d in days)==[0,5,10,15,20]
    assert len({D[s,d,c,'fixed']['votes'] for d in days for c in costs})==1
    for c in costs:
        assert len({D[s,d,c,'pooled']['votes'] for d in days})==1
    for d in days:
        v=[int(D[s,d,c,'local']['votes']) for c in costs]
        assert v==sorted(v)
assert len({r['votes'] for r in D.values() if r['method']=='retrospective'})==1
risk={}
for m in methods:
    risk[m]=[]
    passed=0
    for s in seeds:
        rr=[D[s,d,c,m] for d in days for c in costs]
        risk[m].append(avg(rr,'risk'))
        a=[r for r in rr if r['cost']=='1']
        passed+=int(all(10*int(r['wrong'])<=int(r['inside']) for r in a)
                    and 200*sum(int(r['outside_damage']) for r in a)<=100000-sum(int(r['inside']) for r in a))
    bycost=[avg([D[s,d,c,m] for s in seeds for d in days],'risk') for c in costs]
    print('D',m,round(mean(risk[m]),5),[round(x,4) for x in bycost],passed,
          Counter(int(r['votes']) for r in D.values() if r['method']==m))
reduction=100*(1-mean(risk['local'])/mean(risk['fixed']))
benefit=delta(risk['fixed'],risk['local'])
print('reduction',reduction,'benefit',benefit,'pooled-local',delta(risk['pooled'],risk['local']))
print('D pass',reduction>=10 and benefit[1]>0 and mean(risk['local'])<mean(risk['retrospective']))

seeds=list(map(str,range(3500,3524)))
methods=['always','today','history']
E=read('E','seed method day',[seeds,methods,days])
for r in E.values():
    d=int(r['day'])
    a=[float(r['r'+str(i+1)]) for i in range(d)]
    assert abs(mean(a)-float(r['mean']))<1e-6
    assert abs(a[-1]-float(r['new']))<1e-6
    assert abs(float(r['harm'])-float(r['fix'])-float(r['loss']))<1e-6
    assert int(r['ok'])==(min(a)>=90 and float(r['harm'])<=.5)
    accepted=r['method']=='always' or (float(r['valid_gain'])>=2 and float(r['valid_max_loss'] or 0)<=1)
    assert int(r['accept'])==accepted
    assert r['restore']==('' if accepted else '1')
    if not accepted and d>1: assert float(r['interference'])==0
    assert (r['altered_reject']!='')==(d==3)
    assert r['altered_restore']==('1' if r['altered_reject']=='1' else '')
interference,final={},{}
for m in methods:
    rows=[E[s,m,d] for s in seeds for d in days]
    last=[E[s,m,'5'] for s in seeds]
    interference[m]=[avg([E[s,m,d] for d in days[1:]],'interference') for s in seeds]
    final[m]=[float(r['mean']) for r in last]
    print('E',m,'accepted by day',[sum(int(E[s,m,d]['accept']) for s in seeds) for d in days],
          'altered rejected',sum(int(E[s,m,'3']['altered_reject']) for s in seeds),
          'interference/new/final/harm/ok',mean(interference[m]),avg(rows,'new'),mean(final[m]),
          avg(last,'harm'),sum(int(r['ok']) for r in last))
benefit=delta(interference['always'],interference['history'])
loss=delta(final['always'],final['history'])
print('benefit',benefit,'loss',loss)
print('E pass',benefit[1]>0 and loss[0]<=2,'positive control',sum(int(E[s,'history','3']['altered_reject']) for s in seeds)>=23)
