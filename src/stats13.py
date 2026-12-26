import csv,statistics as st,math,sys
def load(name):
 with open('dati/13-'+name+'.csv') as f:return [{k:v if k in ['mode','scenario','h'] else float(v) for k,v in row.items()} for row in csv.DictReader(f)]
extra='--ripasso' in sys.argv
rows=load('ripasso' if extra else 'decisioni')
def data(s,m,qq=(1,2,3,4)):
 g=[x for x in rows if x['scenario']==s and x['mode']==m and x['q'] in qq]
 out=[]
 for seed in sorted(set(x["seed"] for x in g)):
  a=[x for x in g if x['seed']==seed]
  assert len(a)==len(qq)
  v={k:100*sum(x[k] for x in a)/(len(qq)*256) for k in ['queries','different','wrong','old','oldSteps','blocked','stops']}
  v['queries']/=32;v['old']/=32
  v['acc']=100-v['wrong'];v['recall']=100*a[-1]['tp']/384
  v['us']=a[0]['medianUs'];out.append(v)
 return out
def ci(d,log=False):
 if log:d=list(map(math.log,d))
 m=st.mean(d);h=2.04*st.stdev(d)/math.sqrt(len(d))
 return tuple(round(math.exp(x) if log else x,4) for x in [m,m-h,m+h])
def compare(s,m,k,ref,q=(1,2,3,4)):
 print(s,m,ref,k,ci([x[k]/y[k] if k=='us' else x[k]-y[k] for x,y in zip(data(s,m,q),data(s,ref,q))],k=='us'))
if __name__=='__main__' and extra:
 for s in ['stabile','cambio']:
  for q in [(3,4),(4,)]:
   print(s,q,'ispezioni %, difformi %, ottimo %, vie obsolete %, richiamo legami %, us intera sequenza')
   for m in dict.fromkeys(x['mode'] for x in rows):
    a=data(s,m,q)
    print(m,*[round(st.mean(x[k] for x in a),4) for k in ['queries','different','acc','old','recall']],round(st.median(x['us'] for x in a),2))
 for m in ['filtro','ripeti','revisione','verifica']:
  compare('cambio',m,'different','ripasso',(3,4))
 compare('cambio','ripasso','us','completo')
 for m in ['revisione','filtro','ripeti','ripasso']:
  a=[x for x in rows if x['mode']==m and x['q']==4 and x['scenario']=='cambio']
  print(m,'aggiornamenti, scarti',*[st.mean(x[k] for x in a) for k in ['updates','rejected']])
if __name__=='__main__' and not extra:
 links=load('legami')
 for k in ['0','64','256','1024','mix']:
  a=[x for x in links if x['h']==k];print(k,'TP,FP,FN,unseen',*[st.mean(x[v] for x in a) for v in ['tp','fp','fn','unseen']])
 for s,q in [('stabile',(1,2,3,4)),('cambio',(3,4)),('cambio',(4,))]:
  print(s,q,'ispezioni %, difformi %, ottimo %, vie obsolete %, passi con ricordi obsoleti %, illegali %, stop %, richiamo legami %, us totali')
  for m in dict.fromkeys(x['mode'] for x in rows):
   if len(q)==1 and m not in ['verifica','revisione','esperto']:continue
   a=data(s,m,q);print(m,*[round(st.mean(x[k] for x in a),4) for k in ['queries','different','acc','old','oldSteps','blocked','stops','recall']],round(st.median(x['us'] for x in a),2))
 compare('stabile','mescolato','different','esperto')
 compare('stabile','completo','us','esperto')
 compare('cambio','verifica','different','revisione',(3,4))
 compare('cambio','verifica','different','revisione',(4,))
 compare('cambio','completo','us','revisione')
if __name__=='__main__' and '--trasferimento' in sys.argv:
 d=list(csv.DictReader(open('dati/13-trasferimento.csv')))
 for m in ['originale','cambiata','altra']:
  for k in ['64','256','1024','mix','revision']:
   a=[100*float(r['punti'])/int(r['n']) for r in d if r['mappa']==m and r['memoria']==k]
   print(m,k,ci(a))
