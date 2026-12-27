from pathlib import Path
import csv,json,statistics as st,math

with open('dati/15.csv') as fp:
    rows=list(csv.DictReader(fp))
assert len(rows)==96
groups={}
avg={}
for name in ['base','casuale','incertezza','errore']:
    g=[r for r in rows if r['metodo']==name]
    assert [int(r['seed']) for r in g]==list(range(24,48))
    groups[name]=g
    a={k:st.mean(float(r[k]) for r in g) for k in list(g[0])[2:] if g[0][k]}
    a['wins']=sum(float(r['n256'])>=90 for r in g)
    avg[name]=a
    print(name,{k:round(x,4) for k,x in a.items()})
    for r,b in zip(g,groups['base']):
        assert abs(float(r['n8'])-float(b['n8'])-100*(int(r['recuperati'])-int(r['persi']))/2048)<.000002
d=[float(a['n256'])-float(b['n256']) for a,b in zip(groups['errore'],groups['casuale'])]
m=st.mean(d)
half=2.068658*st.stdev(d)/math.sqrt(24)
success=m>half and all(avg['errore'][k]>=avg['base'][k]-1 for k in ['n4','n8'])
print('difference',m,m-half,m+half, 'wins',sum(x>0 for x in d),'primary',success)
with open('dati/15-controllo.csv') as fp:
    gate=list(csv.DictReader(fp))
assert [int(r['seed']) for r in gate]==list(range(24,48))
if Path('src/15.html').exists():
    data=dict(groups=groups,avg=avg,gate=gate)
    Path('Engram-15.html').write_text(Path('src/15.html').read_text().replace('/*STATS*/',json.dumps(data)))
