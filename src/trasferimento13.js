'use strict';
// Compito nuovo: quale tra due chiusure danneggia più viaggiatori?
// Stesso numero di vie per i candidati, traffico nuovo a ogni episodio.
const {env,history,restore,serialize,run,R,S}=require('./esperienza13');
const {rng}=require('./rete'),{int}=require('./motore12');
const fs=require('node:fs'),assert=require('node:assert/strict');
const out=[],examples=[];
for(let seed=17001;seed<=17032;seed++){
 const e=env(seed),mem=history(seed,e.paths[0]),r=rng(seed*3019+77);
 for(const m of Object.keys(mem))mem[m]=restore(serialize(mem[m]));
 const other=env(seed+3000);
 const old=mem[1024],revised=run(e,mem,true,'revisione').b;
 const models={'64':mem[64],'256':mem[256],'1024':old,mix:mem.mix,revision:revised};
 for(const [name,truth] of [['originale',e.indices[0]],['cambiata',e.indices[1]],['altra',other.indices[0]]]){
  const count=Array.from({length:S},(_,i)=>truth.subarray(i*R,i*R+R).reduce((a,v)=>a+v,0));
  const pairs=[];
  for(let i=0;i<S;i++)for(let j=i+1;j<S;j++)if(count[i]>0&&count[i]===count[j])pairs.push([i,j]);
  const hits={},ties={};
  for(const key in models)hits[key]=ties[key]=0;
  let done=0;
  while(done<512){
   const [i,j]=pairs[int(r,0,pairs.length-1)],traffic=Array.from({length:R},()=>int(r,1,100));
   const score=(w,k)=>traffic.reduce((s,n,a)=>s+(w[k*R+a]>=.5?n:0),0);
   const v1=score(truth,i),v2=score(truth,j);
   if(v1===v2)continue;
   const predicted={};
   for(const [key,b] of Object.entries(models)){
    const a=score(b.w,i),c=score(b.w,j);
    predicted[key]=[a,c];
    if(a===c){ties[key]++;hits[key]+=.5}
    else hits[key]+=(a>c)===(v1>v2);
   }
   if(seed===17001&&done<8)examples.push({name,i,j,n:count[i],v1,v2,predicted});
   done++;
  }
  for(const key in models)out.push([seed,name,key,done,hits[key],ties[key]]);
 }
}
fs.writeFileSync('dati/13-trasferimento.csv','seed,mappa,memoria,n,punti,pari\n'+out.join('\n')+'\n');
fs.writeFileSync('dati/13-esempi.json',JSON.stringify(examples)+'\n');
const check=restore(fs.readFileSync('dati/13-memoria.json','utf8')),a=env(15001);
assert.deepEqual(check,history(15001,a.paths[0])[1024]);
const seq=[];
run(a,{1024:check},false,'esperto',(t,y)=>seq.push(y));
run(a,{1024:check},false,'completo',(t,y)=>assert.equal(seq[t-1],y));
console.log('Memoria 15001 riletta in un processo distinto, 1024 decisioni confermate.');
