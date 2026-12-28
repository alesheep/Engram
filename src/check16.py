"""Audit per seed, run from the project root."""
import csv,statistics as st,math
from collections import Counter
from pathlib import Path

def read(block,lo,n):
    with open(Path('dati')/('16'+block+'.csv')) as f:
        rows=list(csv.DictReader(f))
    assert Counter(int(r['seed']) for r in rows)==Counter({s:n for s in range(lo,lo+24)})
    assert len({(r['seed'],r['method'],r.get('day'),r.get('trial')) for r in rows})==len(rows)
    assert all(r['block']==block for r in rows)
    return rows

def show(rows,keys):
    for method in dict.fromkeys(r['method'] for r in rows):
        a=[r for r in rows if r['method']==method]
        print(method,*[round(st.mean(float(r[k]) for r in a),4) if a[0][k] else '-' for k in keys.split()],sum(int(r['ok']) for r in a))

def passed(r):
    return min(float(r['r'+str(i+1)]) for i in range(5) if r.get('r'+str(i+1)))>=90 and float(r['harm'])<=.5

def interval(d):
    m=st.mean(d)
    h=2.068658*st.stdev(d)/math.sqrt(24)
    return tuple(round(v,4) for v in (m,m-h,m+h))

for b,lo,n in [('A',200,8),('B',248,2),('C',224,35),('D',272,15),('E',296,6)]:
    rows=read(b,lo,n)
    print(b)
    if b!='B':
        for r in rows:
            assert abs(float(r['harm'])-float(r['fix'])-float(r['loss']))<.000002
            assert int(r['ok'])==(passed(r) and float(r.get('nullharm') or 0)<=.5)
    if b=='A':
        show(rows,'r1 harm fix loss nullharm nullfix border')
    if b=='B':
        for r in rows:
            assert int(r['ok'])==(min(float(r[k]) for k in ('aa','ab','ba','bb'))>=90 and max(float(r['harmA']),float(r['harmB']))<=.5 and r['restart']!='0')
        show(rows,'aa ab ba bb harmA harmB restart')
        print('four',sum(min(float(r[k]) for k in ('aa','ab','ba','bb'))>=90 for r in rows if r['method']=='gate'))
    if b in 'CD':
        final=[r for r in rows if r['day']=='5']
        show(final,'r1 r2 r3 r4 r5 harm fix loss')
        for method in dict.fromkeys(r['method'] for r in rows):
            print(method,[sum(int(r['ok']) for r in rows if r['method']==method and int(r['day'])==i) for i in range(1,6)])
        if b=='D':
            means={(r['seed'],r['method']):st.mean(float(r['r'+str(i)]) for i in range(1,6)) for r in final}
            for method in ['random','noedge']:
                print('select minus',method,interval([means[str(s),'select']-means[str(s),method] for s in range(lo,lo+24)]))
    if b=='E':
        counts=Counter()
        good=0
        for s in range(lo,lo+24):
            a=sorted([r for r in rows if int(r['seed'])==s],key=lambda r:(int(r['method']),int(r['trial'])))
            v=next((r for r in a if float(r['recall'])>=90 and float(r['false'])<=.5),None)
            ref=next((r['method'] for r in a if passed(r)),'none')
            choice=v['method'] if v else 'none'
            assert all(r['choice']==choice and r['reference']==ref and int(r['selected'])==(r is v) for r in a)
            counts[choice,ref]+=1
            good+=int(v is not None and passed(v))
        print(counts,'selected pass',good)
