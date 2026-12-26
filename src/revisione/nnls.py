import os,subprocess,json
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.optimize import nnls
js="""
const {rng}=require('./src/rete'),{int}=require('./src/motore12'),{env,history}=require('./src/esperienza13')
for(let seed=15001;seed<=15032;seed++){
 const r=rng(seed*1237+467),e=env(seed),A=[];
 for(let t=1;t<=256;t++){
  const x=Uint8Array.from({length:128},()=>int(r,2,8)),next=x.slice();
  const i=int(r,0,127);next[i]+=r()<.5?-1:1;
  if(r()<.5)next[(i+int(r,1,127))%128]+=r()<.5?-1:1;
  A.push([...x].map((v,j)=>next[j]-v))
 }
 console.log(JSON.stringify([seed,A,[...e.indices[0]],[...history(seed,e.paths[0])[256].w]]))
}
"""
data=[]
for line in subprocess.check_output(['node','-e',js]).splitlines():
 seed,X,T,W=json.loads(line)
 X=np.array(X,float);T=np.array(T).reshape(128,32);W=np.array(W).reshape(T.shape)
 Y=X@T
 fit=np.column_stack([nnls(X,y)[0] for y in Y.T])
 def counts(w):return [((w>=.5)&(T==1)).sum(),((w>=.5)&(T==0)).sum()]
 data.append([seed,*counts(W),*counts(fit)])
a=np.asarray(data);print(a.mean(0));d=a[:,3]-a[:,1];print(d.mean(),2.04*d.std(ddof=1)/np.sqrt(32));np.savetxt("dati/revisione13.csv",a,fmt="%d",delimiter=",",header="seed,tp_online,fp_online,tp_nnls,fp_nnls",comments="");print(65536/(32*(1-.215047)))
