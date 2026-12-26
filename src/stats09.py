import csv,statistics as st
def load(name):
 with open('dati/09-'+name+'.csv') as f:
  return list(csv.DictReader(f))
T,P=load('trasferimento'),load('plasticita')
def col(model,k,n=None):
 rows=[x for x in (P if n is None else T) if x['modello']==model and (not n or int(x['n'])==n)]
 assert [int(r['seed']) for r in rows]==list(range(4001,4065))
 return [float(r[k]) for r in rows]
def interval(a,b):
 d=[x-y for x,y in zip(a,b)]
 m=st.mean(d);s=1.998*st.stdev(d)/8
 print('media, limite basso, alto, vittorie',m,m-s,m+s,sum(v>0 for v in d))
for t in ['stato','casuale','scambio','sensori','vero']:
 print(t,[round(st.mean(col(t,k,n))*100,3) for n in (16,64,256) for k in ('standard','forte')])
for k in ('standard','forte'):
 interval(col('stato',k,64),col('casuale',k,64))
for t in ['fermo','lettore','ripasso','separato','interna','errato','solo_rete']:
 print(t,[round(st.mean(col(t,k)),6) for k in ('A','B','perdita_A','delta_lettore','delta_rete','quota_B1')])
interval(col('separato','B'),col('fermo','B'))
interval(col('interna','B'),col('lettore','B'))
interval(col('solo_rete','B'),col('fermo','B'))
