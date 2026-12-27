from pathlib import Path
import csv,json,statistics as st,math

def read(path):
    with open(path) as f:
        return list(csv.DictReader(f))

data=read('dati/14B.csv')
prior={(r['seed'],r['relazione']):r['base'] for r in read('dati/14.csv') if r['k']=='8'}
assert len(data)==480
print('verifiche',sum(prior[r['seed'],r['relazione']]==r['verifica14'] for r in data if r['rango']=='1'),'/96')
names=list(dict.fromkeys(r['relazione'] for r in data))
metrics=list(data[0])[3:-1]
allstats={}
for name in ['Tutte']+names:
    series=[]
    for rank in [1,2,4,8,16]:
        rows=[r for r in data if int(r['rango'])==rank and name in ('Tutte',r['relazione'])]
        assert len(rows)==len(set((r['seed'],r['relazione']) for r in rows))==(96 if name=='Tutte' else 12)
        avg={m:st.mean(float(r[m]) for r in rows) for m in metrics}
        scores=[st.mean(float(r['netto']) for r in rows if int(r['seed'])==s) for s in range(12)]
        if rank==1:
            ref=scores
        delta=[a-b for a,b in zip(scores,ref)]
        avg.update(rango=rank,delta=st.mean(delta),err=2.201*st.stdev(delta)/math.sqrt(12),wins=sum(d>0 for d in delta))
        series.append(avg)
    allstats[name]=series
    print(name, [round(v['netto'],2) for v in series],*[round(series[1][k],2) for k in ('delta','err','wins')])
for v in allstats['Tutte']:
    print({k:round(x,3) for k,x in v.items()})
if Path('src/14B.html').exists():
    Path('Engram-14B.html').write_text(Path('src/14B.html').read_text().replace('/*STATS*/',json.dumps(allstats)))
