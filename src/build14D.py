from pathlib import Path
import csv,json,statistics as st,math

def read(suffix):
    with open('dati/14D'+suffix+'.csv') as f:
        return list(csv.DictReader(f))

curves,features=read(''),read('-ingressi')
names=list(dict.fromkeys(r['relazione'] for r in curves))
assert len(names)==8 and len(curves)==384 and len(features)==288
assert len(set((x['seed'],x['relazione'],x['metodo']) for x in features))==288
full={(r['seed'],r['relazione']):int(r['successi']) for r in features if r['metodo']=='supervisionato'}
for r in curves:
    assert int(r['successi'])+int(r['persi'])==full[r['seed'],r['relazione']]
    assert sum(int(r[f]) for f in ['accettati','evitati','persi'])==2048

def mean(rows,k):
    return st.mean(float(r[k]) for r in rows)

stats={}
for name in ['Tutte']+names:
    a={}
    for method in ('due','soglia','supervisionato'):
        g=[r for r in features if r['metodo']==method and name in ('Tutte',r['relazione'])]
        a[method]=dict(exact=sum(int(r['esatto']) for r in g),n=len(g),size=mean(g,'numero'),
                       net=mean(g,'successi')*100/2048,other=mean(g,'interferenze')*100/2048)
    for pct in (25,50,75,100):
        g=[r for r in curves if int(r['copertura'])==pct and name in ('Tutte',r['relazione'])]
        assert len(g)==len({(r['seed'],r['relazione']) for r in g})==a['due']['n']
        def gain(r):
            return 100*(int(r['successi'])/int(r['accettati'])-full[r['seed'],r['relazione']]/2048)
        d=[st.mean(gain(r) for r in g if int(r['seed'])==s) for s in range(12)]
        v={k:mean(g,k)*100/2048 for k in ('successi','persi','evitati','interferenze')}
        v.update(rate=v['successi']*100/pct,delta=st.mean(d),err=2.201*st.stdev(d)/math.sqrt(12),
                 wins=sum(x>0 for x in d),brier=mean(g,'brier'),ref=mean(g,'brier_base'),
                 failures=pct-v['successi'],balance=2*v['successi']-pct)
        a[pct]=v
    stats[name]=a
    if name=='Tutte':
        for k,r in a.items():
            print(k,{f:round(x,4) for f,x in r.items()})
    else:
        print(name,*[(a[k]['exact'],round(a[k]['net'],2)) for k in ('due','soglia','supervisionato')],round(a[75]['rate'],2))
print('null',sum(int(r['n_null']) for r in features if r['n_null']))
if Path('src/14D.html').exists():
    Path('Engram-14D.html').write_text(Path('src/14D.html').read_text().replace('/*STATS*/',json.dumps(stats)))
