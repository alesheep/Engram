import sys
extra='--prudente' in sys.argv
start=8001 if extra else 7001
import csv,statistics as st
rows=list(csv.DictReader(open('dati/11-verifica.csv' if extra else 'dati/11-apprendimento.csv')))
def sample(s,m):
 a=[{k:float(v) for k,v in x.items() if k not in ('mode','scenario')} for x in rows if x['mode']==m and x['scenario']==s]
 assert [x['seed'] for x in a]==list(range(start,start+64))
 for x in a:
  x['acc']=100*x['hit']/x['n']
  x['c']=100*x['hitC']/max(x['nC'],1)
  assert abs(x['score']-x['acc']+5*x['writes']/x['n'])<1e-8
 return a
def delta(a,b,k):
 d=[x[k]-y[k] for x,y in zip(a,b)]
 v=st.mean(d);h=1.998*st.stdev(d)/8
 return [round(x,4) for x in (v,v-h,v+h)]
for s in ('misto','noti','rapido'):
 print(s,'acc, C, scritture, note, score, aperture premature')
 for m in (['primo'] if extra else [])+['accumulo','sempre','congiunto','appreso']:
  a=sample(s,m)
  print(m,*[round(st.mean(x[k] for x in a),4) for k in ('acc','c','writes','known','score')],sum(x['early'] for x in a))
 b=sample(s,'congiunto')
 for k in ('score','acc','c'):print(k,delta(a,b,k))
