import csv,math,statistics as st,sys
data=list(csv.DictReader(open(sys.argv[1] if len(sys.argv)>1 else 'dati/12-verifica.csv')))
def geo(a,b,k):
 d=[math.log(float(x[k])/float(y[k])) for x,y in zip(a,b)]
 v=st.mean(d);h=2.04*st.stdev(d)/math.sqrt(len(d))
 return tuple(round(math.exp(i),3) for i in [v,v-h,v+h])
for f in ['breve','estesa','ampia']:
 print(f,'prima, seconda, coppia %, p50/p95 in ns per prima/seconda/totale, IC B/modello p50 e p95 revisione, p50 totale')
 groups={m:[x for x in data if x['family']==f and x['m']==m] for m in 'ABCDEFGHIJ'}
 for m,a in groups.items():
  assert [int(x['seed']) for x in a]==list(range(13001,13033))
  print(m,*[round(st.mean(100*int(r[k])/int(r['N']) for r in a),2) for k in ('first','second','both')],
   *[st.median(int(r[k]) for r in a) for k in ('first50','first95','second50','second95','total50','total95')],
   *[geo(groups['B'],a,k) for k in ('second50','second95','total50')])
 for ref,m in [('F','G'),('F','H'),('H','G'),('D','G')]:
  print(ref+'/'+m,*[geo(groups[ref],groups[m],k) for k in ('second50','second95','total50')])
a=list(csv.DictReader(open('dati/12-trasferimento.csv')))
for m in ('continuo','binario','q2','q4','q8','random','scambiato','ripasso'):
 s=[100*int(r['good'])/int(r['N']) for r in a if r['mode']==m]
 print(m,round(st.mean(s),3),round(2.04*st.stdev(s)/math.sqrt(len(s)),3))
g=list(csv.DictReader(open('dati/12-router.csv')))
off=[x for x in g if x['cut']=='off']
for k in ['off','-4','-2','0']:
 a=[x for x in g if x['cut']==k]
 print('router',k,*[round(st.mean(int(r[key])/256 for r in a),5) for key in ['optimal','visits','gates']],geo(off,a,'p50ns'),geo(off,a,'p95ns'))
