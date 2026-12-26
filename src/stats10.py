import csv,statistics as st,collections
import sys
second='--verifica' in sys.argv
start=5001 if second else 4001
data=collections.defaultdict(list)
for row in csv.DictReader(open('dati/10-verifica.csv' if second else 'dati/10.csv')):
 data[row['scenario'],float(row['rumore']),row['strategia'],int(row['seed'])].append({k:int(v) for k,v in row.items() if k not in ('scenario','mondo','rumore','strategia')})
def series(mode,key='corrette',blocks=None,scenario='ABACAC',noise=.05):
 out=[]
 for seed in range(start,start+64):
  rows=[r for r in data[scenario,noise,mode,seed] if not blocks or r['blocco'] in blocks]
  assert rows
  val=sum(r[key] for r in rows)
  if key in ['corrette','contesto']:val=100*val/sum(r['n'] for r in rows)
  if key=='attesa':val/=len(rows)
  out.append(val)
 return out
def compare(m1,m2,**kw):
 d=[a-b for a,b in zip(series(m1,**kw),series(m2,**kw))]
 v=st.mean(d);s=1.998*st.stdev(d)/8
 print(m1,m2,'media, limiti IC, vittorie',v,v-s,v+s,sum(x>0 for x in d))
def avg(*args,**kw):return round(st.mean(series(*args,**kw)),4)
for m in ['fisso','immediato','accumulo','continuo','informato','selettivo','sempre']+(['congiunto'] if second else []):
 print(m,'ABA 0/5/15',*[avg(m,scenario='ABA',noise=n) for n in (0,.05,.15)],'cambi AAA',avg(m,'cambi',scenario='AAA'))
 if m in ['immediato','accumulo','selettivo']:
  print('contesto, attese B/A, censura',avg(m,'contesto',scenario='ABA'),*[avg(m,'attesa',[i],'ABA') for i in [2,3]],sum(series(m,'censura',[2,3],'ABA')))
 if m!='informato':
  print('ABACAC totale, C, C1, A ritorno, C2, scritture totali e note',avg(m),avg(m,blocks=[4,6]),*[avg(m,blocks=[i]) for i in [4,5,6]],avg(m,'aggiornamenti'),avg(m,'aggiornamenti',[1,2,3,5]))
compare('accumulo','fisso',scenario='ABA')
compare('selettivo','accumulo',blocks=[4,6])
for s,n in [('AAA',.05),('ABA',0),('ABA',.05),('ABA',.15),('ABACAC',.05)]:
 print(s,n,'creazioni per blocco',[sum(series('selettivo','creazioni',[i],s,n)) for i in range(1,len(s)+1)])
if second:
 compare('congiunto','accumulo',blocks=[4,6])
 compare('congiunto','selettivo',blocks=[4,6])
 compare('congiunto','sempre',blocks=[4,6])
 compare('congiunto','sempre')
 for s,n in [('AAA',.05),('ABA',0),('ABA',.05),('ABA',.15),('ABACAC',.05)]:
  print(s,n,'aperture congiunto',[sum(series('congiunto','creazioni',[i],s,n)) for i in range(1,len(s)+1)])
