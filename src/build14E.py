from pathlib import Path
import csv,statistics as st,math,json

with open('dati/14E.csv') as f:
    rows=[{k:float(v) for k,v in row.items()} for row in csv.DictReader(f)]
assert len(rows)==24 and [r['seed'] for r in rows]==list(range(24))
for row in rows:
    row['polar']=max(row['mix2'],100-row['mix2'])
    assert all(0<=v<=100 for v in row.values())
means={k:st.mean(r[k] for r in rows) for k in rows[0] if k!='seed'}
for k,x in means.items():
    scores=[r[k] for r in rows]
    print(k,round(x,3),round(min(scores),2),round(max(scores),2),sum(v>=90 for v in scores))
delta=[r['mix8']-r['initial8'] for r in rows]
d=st.mean(delta)
half=2.068658*st.stdev(delta)/math.sqrt(24)
wins=sum(r['mix8']>=90 for r in rows)
passed=means['mix8']>=90 and wins>=18 and d>half
print('difference',d,d-half,d+half,'pass',passed)
with open('dati/14E-ordine.csv') as f:
    extra=list(csv.DictReader(f))
assert len(extra)==96
orders=[]
for short in ['0','1']:
    pair=[]
    for mode in ['misto','blocchi']:
        g=[r for r in extra if r['coppie']==short and r['ordine']==mode]
        assert [int(r['seed']) for r in g]==list(range(24,48))
        summary={k:st.mean(float(r[k]) for r in g) for k in ('n2','n3','n4','n8','and_learned')}
        summary['wins']=sum(float(r['n8'])>=90 for r in g)
        pair.append([float(r['n8']) for r in g])
        orders.append(summary)
        print(short,mode,{k:round(v,2) for k,v in summary.items()})
    gap=[b-a for a,b in zip(*pair)]
    print('order gap',st.mean(gap),'+/-',2.068658*st.stdev(gap)/math.sqrt(24))
if Path('src/14E.html').exists():
    data=dict(weights=json.loads(Path("dati/14E-pesi.json").read_text()),orders=orders,rows=rows,avg=means,wins=wins,passed=passed)
    Path('Engram-14E.html').write_text(Path('src/14E.html').read_text().replace('/*STATS*/',json.dumps(data)))
