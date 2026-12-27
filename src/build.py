from pathlib import Path
import json
old=Path('archivio/07.html').read_text()
panel=Path('src/pannello.html').read_text().replace('/*ENGINE*/',Path('src/rete.js').read_text()).replace('/*DATA*/',json.dumps(Path('dati/08.csv').read_text()))
Path('Engram.html').write_text(old.replace('Semiotica 07','Stato continuo 08',1).replace('>07</span>','>08</span>',1).replace('>SEMIOTICA<','>STATO CONTINUO<',1).replace('</header>','</header>'+panel,1))
page=Path('Engram.html')
data=[Path('dati/09-'+k+'.csv').read_text() for k in ('trasferimento','plasticita')]
p9=Path('src/pannello09.html').read_text().replace('/*CSV9*/',json.dumps(data))
page.write_text(page.read_text().replace('Stato continuo 08','Memoria plastica 09',1).replace('>08</span>','>09</span>',1).replace('>STATO CONTINUO<','>MEMORIA PLASTICA<',1).replace('</header>','</header>'+p9,1))
import csv,statistics
rows=list(csv.DictReader(open('dati/10-verifica.csv')))
report={}
for m in ('accumulo','sempre','selettivo','congiunto'):
    groups=[[r for r in rows if r['strategia']==m and r['scenario']=='ABACAC' and int(r['seed'])==s] for s in range(5001,5065)]
    def total(g,k):return sum(int(r[k]) for r in g)
    def accuracy(g):return 100*total(g,'corrette')/total(g,'n')
    report[m]=dict(all=statistics.mean(map(accuracy,groups)),C=statistics.mean(accuracy([r for r in g if r['mondo']=='C']) for g in groups),early=sum(total(g[:3],'creazioni') for g in groups),updates=statistics.mean(total(g,'aggiornamenti') for g in groups))
files=[Path('dati/10-traccia'+tag+'.csv').read_text() for tag in ('-verifica','')]
p10=Path('src/pannello10.html').read_text().replace('/*DATA10*/',json.dumps([files,report]))
page.write_text(page.read_text().replace('Memoria plastica 09','Contesto e plasticità 10',1).replace('>09</span>','>10</span>',1).replace('>MEMORIA PLASTICA<','>CONTESTO<',1).replace('</header>','</header>'+p10,1))
import base64
books={f.stem:base64.b64encode(f.read_bytes()).decode() for f in Path('dati/semi11').glob('*.bin')}
books=dict(sorted(books.items()))
stats={}
with open('dati/11-verifica.csv') as table:
    records=list(csv.DictReader(table))
for scenario in ('misto','noti','rapido'):
    stats[scenario]={}
    for model in ('appreso','congiunto','primo'):
        group=[x for x in records if x['scenario']==scenario and x['mode']==model]
        assert len(group)==64
        stats[scenario][model]=[statistics.mean(100*int(x['hit'])/int(x['n']) for x in group),statistics.mean(int(x['writes']) for x in group),sum(int(x['early']) for x in group)]
p11=Path('src/pannello11.html').read_text().replace('/*MEM11*/',Path('src/memoria11.js').read_text()).replace('/*DATA11*/',json.dumps([books,stats]))
page.write_text(page.read_text().replace('Contesto e plasticità 10','Memoria e semi 11',1).replace('>10</span>','>11</span>',1).replace('>CONTESTO<','>SEMI<',1).replace('</header>','</header>'+p11,1))
examples=json.loads(Path('dati/12-esempi.json').read_text())
raw=Path('dati/12-verifica.csv').read_text()
records=list(csv.DictReader(raw.splitlines()))
times={}
for family in ('breve','estesa','ampia'):
    times[family]={}
    for model in 'ABCDEFGHIJ':
        group=[x for x in records if x['family']==family and x['m']==model]
        assert len(group)==32
        times[family][model]={k:statistics.median(int(x[k]) for x in group) for k in list(group[0])[-6:]}
with open('dati/12-trasferimento.csv') as table:
    tr=list(csv.DictReader(table))
acc={m:statistics.mean(100*int(x['good'])/int(x['N']) for x in tr if x['mode']==m) for m in sorted(set(x['mode'] for x in tr))}
p12=Path('src/pannello12.html').read_text().replace('/*DATA12*/',json.dumps([examples,times,acc,raw]))
page.write_text(page.read_text().replace('Memoria e semi 11','Ragionamento latente 12',1).replace('>11</span>','>12</span>',1).replace('>SEMI<','>DECISIONE<',1).replace('</header>','</header>'+p12,1))
with open('dati/13-decisioni.csv') as table:
    rec=[x for x in csv.DictReader(table) if x['scenario']=='stabile']
hist={}
for k in sorted({x['mode'] for x in rec}):
    group=[x for x in rec if x['mode']==k]
    hist[k]=[100*(1-sum(int(x[f]) for x in group)/sum(int(x['n']) for x in group)/den) for f,den in [('different',1),('wrong',1),('queries',32)]]
with open('dati/13-trasferimento.csv') as table:
    rec=list(csv.DictReader(table))
transfer={m:{k:statistics.mean(100*float(r['punti'])/int(r['n']) for r in rec if r['mappa']==m and r['memoria']==k) for k in ('1024','revision','mix')} for m in ('originale','cambiata','altra')}
trace=Path('dati/13-traccia-ripasso.csv').read_text()
p13=Path('src/pannello13.html').read_text().replace('/*DATA13*/',json.dumps([trace,hist,transfer]))
page.write_text(page.read_text().replace('Ragionamento latente 12','Esperienza 13',1).replace('>12</span>','>13</span>',1).replace('>DECISIONE<','>ESPERIENZA<',1).replace('</header>','</header>'+p13,1))
with open('dati/14.csv') as table, open('dati/14-controllo.csv') as checks:
    main14,extra14=list(csv.DictReader(table)),list(csv.DictReader(checks))
assert len(main14)==180 and len(extra14)==288
data14={}
for key in ['1','2','4','8','solo','scala','ridge']:
    rows=[r for r in main14+extra14 if r.get('modo',r['k'])==key]
    data14[key]=[]
    for name in dict.fromkeys(r['relazione'] for r in rows):
        group=[r for r in rows if r['relazione']==name]
        assert len(set(r['seed'] for r in group))==12
        vals=[[float(r[f]) for f in ('base','trapianto','netto','casuale','collaterali')] for r in group]
        avg=list(map(statistics.mean,zip(*vals)))
        def ok(a,t,n,c,e):
            return a>=95 and t>=85 and t-c>=30 and e<=5
        data14[key].append([name,ok(*avg),sum(ok(*v) for v in vals),*avg])
p14=Path('src/pannello14.html').read_text().replace('/*DATA14*/',json.dumps(data14))
page.write_text(page.read_text().replace('Esperienza 13','Trapianto 14',1).replace('>13</span>','>14</span>',1).replace('>ESPERIENZA<','>TRAPIANTO<',1).replace('</header>','</header>'+p14,1))
