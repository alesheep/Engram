from pathlib import Path
import csv,json,statistics as st,math

def read(name):
    with open('dati/'+name+'.csv') as f:
        return list(csv.DictReader(f))

data=read('14C')
val=read('14C-validazione')
names=list(dict.fromkeys(r['relazione'] for r in data))
methods=list(dict.fromkeys(r['metodo'] for r in data))
assert len(data)==768 and len(val)==960 and len(names)==8 and len(methods)==8
ranks=[1,2,4,8,16]
# Check every choice independently against the validation CSV.
for row in data:
    m=row['metodo']
    if m not in ('adattivo','nota','unico'):
        continue
    part=[r for r in val if r['seed']==row['seed'] and (m=='unico' or r['relazione']==row['relazione'])
          and r['mappa']==('nota' if m=='nota' else 'stimata')]
    assert len(part)==(40 if m=='unico' else 5)
    assert int(row['rango'])==max(ranks,key=lambda k:sum(float(r['netto']) for r in part if int(r['rango'])==k))
stats={}
for name in ['Tutte']+names:
    stats[name]={}
    scores={}
    for m in methods:
        group=[r for r in data if r['metodo']==m and name in ('Tutte',r['relazione'])]
        assert len(group)==len(set((r['seed'],r['relazione']) for r in group))==(96 if name=='Tutte' else 12)
        avg={f:st.mean(float(r[f]) for r in group) for f in list(data[0])[5:]}
        avg['counts']=[sum(int(r['rango'])==k for r in group) for k in ranks]
        stats[name][m]=avg
        scores[m]=[st.mean(float(r['netto']) for r in group if int(r['seed'])==s) for s in range(12)]
        if name=='Tutte':
            print(m,[round(v,2) for v in list(avg.values())[:-1]],avg['counts'])
    d=[x-y for x,y in zip(scores['adattivo'],scores['unico'])]
    avg=stats[name]['adattivo']
    avg.update(delta=st.mean(d),err=2.201*st.stdev(d)/math.sqrt(12),wins=sum(x>0 for x in d))
    print(name,[round(stats[name][m]['netto'],2) for m in methods],avg['counts'],avg['delta'],avg['err'],avg['wins'])
for j,name in enumerate(names):
    pairs=[(int(r['x']),int(r['y'])) for r in data if r['metodo']=='adattivo' and r['relazione']==name]
    print(name,sum(p==(2*j,2*j+1) for p in pairs),sum(2*j in p for p in pairs))
if Path('src/14C.html').exists():
    Path('Engram-14C.html').write_text(Path('src/14C.html').read_text().replace('/*STATS*/',json.dumps(stats)))
