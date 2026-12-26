const {train,truth,example,mat,rng,infer}=require('./rete');
const mse=(y,z)=>y.reduce((s,v,i)=>s+(v-z[i])**2,0)/y.length;
function test(seed){
 const w=train(seed),init=train(seed,0),r=rng(seed+100000);
 const rows=[];
 for(const n of [2,3,5,8]){
  const sums={};
  for(let i=0;i<256;i++){
   const e=example(r,n),other=example(r,0),a=e.a,t=truth(e.u,a).at(-1);
   const alt={a,u:other.u},noise={a,u:e.u.slice(0,2).concat(other.u.slice(2))};
   const f=infer(w,e),donor=infer(w,alt),sw=infer(w,e,0,donor.states);
   const score=(k,y,target=t)=>sums[k]=(sums[k]||0)+mse(y,target);
   score('rete',f.y);score('iniziale',infer(init,e).y);
   score('zero',[0,0]);score('inverso',infer(w,{u:e.u,a:a.slice().reverse()}).y);
   score('scambio',sw.y);score('donatore',sw.y,truth(alt.u,a).at(-1));
   score('taglio',infer(w,e,1).y);score('griglia',infer(w,e,-64).y);
   for(const q of [2,16,256])score('q'+q,infer(w,e,q).y);
   score('disturbo',infer(w,noise).y,f.y);
   const j=Math.floor(n/2);
   score('intermedio',mat(w,24,f.states[j],2),truth(e.u,a)[j]);
   for(const [key,p] of [['prima',init],['dopo',w]]){
    const z=u=>infer(p,{u,a:[]}).states[0];
    score('rumore_'+key,z(noise.u),z(e.u));
    score('segnale_'+key,z(other.u.slice(0,2).concat(e.u.slice(2))),z(e.u));
   }
  }
  for(const k in sums)sums[k]=Math.sqrt(sums[k]/256);
  rows.push({seed,n,...sums});
 }
 return rows;
}
const rows=Array.from({length:64},(_,i)=>test(4001+i)).flat();
require('fs').writeFileSync('dati/08.csv',[Object.keys(rows[0]),...rows.map(Object.values)].join('\n')+'\n');
