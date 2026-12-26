import csv,statistics as s
data=[{k:float(v) for k,v in x.items()} for x in csv.DictReader(open('dati/08.csv'))]
for n in [2,3,5,8]:
 rows=[r for r in data if r['n']==n]
 assert len(rows)==64
 for k in list(rows[0])[2:]:
  x=[r[k] for r in rows]
  print(n,k,'%.5g %.5g %.5g %.5g'%(s.mean(x),2*s.stdev(x)/8,s.median(x),max(x)))
 print('rete<.01',sum(r['rete']<.01 for r in rows))
