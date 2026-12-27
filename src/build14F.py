"""Aggregate the 14F records and create a self-contained monitor."""
from pathlib import Path
import csv,json,statistics as st,math

def read(name,n):
    with open('dati/14F-'+name+'.csv') as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==n
    return rows

def select(rows,**filters):
    g=[r for r in rows if all(r[k]==str(v) for k,v in filters.items())]
    assert len(g)==len({r['seed'] for r in g})==24
    return sorted(g,key=lambda r:int(r['seed']))

def values(g,k):
    return [float(r[k]) for r in g]

def stats(g,*keys):
    s={k:st.mean(values(g,k)) for k in keys}
    s['wins']=sum(v>=90 for v in values(g,keys[0]))
    return s

def show(label,d):
    print(label,' '.join(f'{v:.2f}' for v in d.values()))

def interval(x):
    m=st.mean(x)
    h=2.068658*st.stdev(x)/math.sqrt(24)
    return [m,m-h,m+h]

sizes=[8,16,32,64,128,256]
doses=read('dosi',192)
copies=read('copie',72)
data={'dose':{},'copies':{},'weights':json.loads(Path('dati/14F-copie.json').read_text())}
for n in [0,1,10,40,100,400]:
    g=select(doses,batch=n)
    s=stats(g,'n8','n2','n32')
    data['dose'][n]=s
    show(n,s)
    if n==0:
        print('diagnostic n2,n8',[(a,b,sum((float(r['n2'])>=90)==a and (float(r['n8'])>=90)==b for r in g)) for a in [True,False] for b in [True,False]])
for name in ['identiche','ordine','dose']:
    g=select(copies,confronto=name)
    s=stats(g,'disaccordo','delta_accuratezza','distanza')
    del s['wins']
    s['abs']=st.mean(map(abs,values(g,'delta_accuratezza')))
    s['max']=max(values(g,'disaccordo'))
    show(name,s)
    data['copies'][name]=s
    if name=='ordine':
        data['disagree']=values(g,'disaccordo')
        print('median',st.median(data['disagree']),'order CI',interval(values(g,'delta_accuratezza')))
        print('max seed',48+data['disagree'].index(s['max']))
scale=read('scala',288)
for name in ['originali','assistite']:
    series=[]
    for n in sizes:
        g=select(scale,gruppo=name,n=n)
        s=stats(g,'accuratezza','margine')
        s['wins_margin']=sum(v>=90 for v in values(g,'margine'))
        series.append(s)
        show((name,n),s)
        if n==8:
            base=values(g,'accuratezza')
    print('delta 256-8',interval([v-b for v,b in zip(values(g,'accuratezza'),base)]))
    data[name]=series
other=read('or',576)
for model in ['parita','OR']:
    for hard in [0,1]:
        series=[]
        for n in sizes:
            g=select(other,modello=model,singolo=hard,n=n)
            s=stats(g,'accuratezza','sensibilita','specificita')
            series.append(s)
            show((model,hard,n),s)
        data[model+str(hard)]=series
if Path('src/14F.html').exists():
    Path('Engram-14F.html').write_text(Path('src/14F.html').read_text().replace('/*STATS*/',json.dumps(data)))
