import csv,statistics as st,math,sys
def load(name):
 with open('dati/12-'+name+'.csv') as f:
  return [{k:(v if k in ('m','family','fase','kind') else float(v)) for k,v in row.items()} for row in csv.DictReader(f)]
def ci(x):
 v=st.mean(x);d=2.04*st.stdev(x)/math.sqrt(len(x))
 return tuple(round(i,4) for i in [v,v-d,v+d])
def select(rows,**filters):
 out=[r for r in rows if all(r[k]==v for k,v in filters.items())]
 assert [r['seed'] for r in out]==list(range(12001,12033))
 return out
def pct(rows,key,den='N'):
 return 100*sum(r[key] for r in rows)/sum(r[den] for r in rows)
probes=load('sonde')
for key in list(probes[0])[2:]:print(key,ci([100*r[key]/r['N'] for r in probes]))
s=load('riposo')
for f in ['breve','estesa']:
 for k in ['random','base','replay','dream']:
  a=select(s,family=f,kind=k)
  print(f,k,round(pct(a,'success'),3),ci([100*(x['success']-y['success'])/256 for x,y in zip(a,select(s,family=f,kind='base'))]))
d=load(sys.argv[1] if len(sys.argv)>1 else 'decisioni')
for f in ['breve','estesa']:
 for phase in ['prima','revisione']:
  print(f,phase,'ottimo, riuscita, extra costo, coppie, valutazioni, p50 e p95 ns, rapporti geometrici B/modello e IC')
  groups={m:select(d,family=f,fase=phase,m=m) for m in 'ABCDEF'}
  for m,a in groups.items():
   def ratio(ref,k):
    log=[math.log(x[k]/y[k]) for x,y in zip(groups[ref],a)]
    return [round(math.exp(t),3) for t in ci(log)]
   print(m,*[round(x,3) for x in [pct(a,'optimal'),pct(a,'valid','solvable'),pct(a,'extra','valid')/100,pct(a,'both'),st.mean(r['neurons'] for r in a),st.median(r['p50ns'] for r in a),st.median(r['p95ns'] for r in a)]],ratio('B','p50ns'),ratio('B','p95ns'))
   if m=='D':print('C/D',ratio('C','p50ns'),'F/D',ratio('F','p50ns'))
