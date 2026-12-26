import csv,json,statistics as st,math

def test(label,a,b):
    assert len(a)==len(b)
    d=[x-y for x,y in zip(a,b)]
    v=st.mean(d)
    h=(1.998 if len(d)==64 else 2.04)*st.stdev(d)/math.sqrt(len(d))
    print(label,'medie, differenza, IC',st.mean(a),st.mean(b),v,v-h,v+h)

def rows(name):
    with open('dati/'+name+'.csv') as f:
        return list(csv.DictReader(f))

a=[0]*64
b=[0]*64
for r in rows('10-verifica'):
    if r['strategia']=='accumulo' and r['scenario']=='ABA' and float(r['rumore'])==.05:
        i=int(r['seed'])-5001
        a[i]+=int(r['corrette'])
        b[i]+=int(r['n'])
with open('dati/revisione10.json') as f:
    test('10 accumulo meno Bayes',[100*x/y for x,y in zip(a,b)],[100*x for x in json.load(f)])
for mode in ('primo','appreso'):
    sub=[r for r in rows('11-verifica') if r['mode']==mode and r['scenario']=='misto']
    assert [int(r['seed']) for r in sub]==list(range(8001,8065))
    with open('dati/revisione11.json') as f:
        test('11 '+mode+' meno soglia',[float(r['score']) for r in sub],json.load(f))
r=rows('revisione13')
for metric in ('tp','fp'):
    test('13 '+metric+' NNLS meno online',[int(x[metric+'_nnls']) for x in r],[int(x[metric+'_online']) for x in r])
