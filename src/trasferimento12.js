'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict');
const {latent,int}=require('./motore12'),{rng,example,infer,truth}=require('./rete');
const ws=JSON.parse(fs.readFileSync('dati/12-pesi.json'));
const rows=[];
// Nuovo compito: scegliere il ponte con maggior riserva a parità di esito binario reale.
// Il ricevente apprende solo un orientamento per la differenza fra due messaggi.
for(let [i,weights] of ws.entries()){
 const seed=12001+i,r=rng(seed+7740000);
 function task(test){
  function crossing(){
   const m=test?int(r,72,93):int(r,15,50),c=int(r,m, test?100:65);
   return {m,c,v:r()-.5};
  }
  const a=crossing();let b;
  do{b=crossing()}while(a.c-a.m===b.c-b.m);
  return {a,b,y:+(a.c-a.m>b.c-b.m)};
 }
 const train=Array.from({length:64},()=>task(false)),test=Array.from({length:1024},()=>task(true));
 for(const mode of ['continuo','binario','q2','q4','q8','random','scambiato','ripasso']){
  const w=weights[mode==='random'?'random':mode==='ripasso'?'replay':'base'];
  const emit=({m,c,v})=>{const z=latent(w,m/100,c/100,v);if(mode.startsWith('q')){const L=2**Number(mode.slice(1))-1;return Math.round(L*Math.min(1,Math.max(0,z/8+.5)))/L*8-4}return mode==='binario'?+(z>0):z};
  const diff=({a,b})=>emit(a)-emit(b);
  let u=0;
  for(const item of train){const d=diff(item);u+=.1*d*(item.y-1/(1+Math.exp(-u*d)))}
  const good=test.reduce((s,item,j)=>s+(+(u*diff(mode==='scambiato'?test[(j+1)%test.length]:item)>0)===item.y),0);
  rows.push([seed,mode,good,test.length,u]);
 }
}
fs.writeFileSync('dati/12-trasferimento.csv','seed,mode,good,N,weight\n'+rows.join('\n')+'\n');
// Controllo di non regressione della 09. Pesi separati, non misura interferenza in una rete condivisa.
const S=require('../dati/esempio09.json'),r=rng(S.seed+400000),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const n=[0,0],correct=[0,0];
while(n[0]+n[1]<512){
 const e=example(r,8);example(r,8);
 const [x,y]=truth(e.u,e.a).at(-1),p=[2*r()-1,2*r()-1],q=[2*r()-1,2*r()-1];
 const label=a=>+(Math.hypot(a-p[0],y-p[1])<Math.hypot(a-q[0],y-q[1]));
 let a=label(x);if(n[a]>=256)continue;n[a]++;
 const z=infer(S.weights,e).states.at(-1),pos=[dot(S.h.slice(0,3),z),dot(S.h.slice(3,6),z)];
 const result=+(dot(pos,p)-dot(pos,q)>S.h[6]*(dot(p,p)-dot(q,q))/2);
 correct[0]+=+(result===a);correct[1]+=+(result===label(-x));
}
assert.deepEqual(correct,[306,449]);console.log('09',correct);
