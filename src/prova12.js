'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),os=require('node:os');
const {rng}=require('./rete'),{int,train,pair,truth,latent,continuous,models}=require('./motore12');
const seeds=Array.from({length:32},(_,i)=>12001+i);
const names=Object.keys(models),rows=[],sleep=[],probes=[],examples=[];
const csv=(name,a)=>fs.writeFileSync('dati/12-'+name+'.csv',[Object.keys(a[0]),...a.map(Object.values)].join('\n')+'\n');
const mean=x=>x.reduce((s,v)=>s+v,0)/x.length;
const pct=(x,p)=>x[Math.ceil(p*x.length)-1];
const clock=process.hrtime.bigint;
const weights=seeds.map(train);
fs.writeFileSync('dati/12-pesi.json',JSON.stringify(weights)+'\n');
const restored=JSON.parse(fs.readFileSync('dati/12-pesi.json'));
assert.deepEqual(restored,weights);
let checksum=0;
function bench(g,w,m,buf){
 const fn=models[m],start=clock();
 const a=fn(g,w,buf);
 const elapsed=Number(clock()-start);
 checksum+=a;
 return elapsed;
}
function evalBatch(set,w,r,seed,family){
 const buf=new Uint8Array(set[0].a.costs.length);
 const times=names.map(()=>[[],[]]);
 // Rotazione dell'ordine iniziale e inversione casuale. Ogni mappa è vista da tutti.
 for(let rep=0;rep<12;rep++)for(let j=0;j<set.length;j++){
  const order=int(r,0,5),dir=r()<.5?1:-1;
  for(let k=0;k<6;k++){
   const ix=(order+dir*k+6)%6,mode=names[ix],v=set[j];
   const p=bench(v.a,w,mode,buf),q=bench(v.b,w,mode,buf);
   if(rep>=3){times[ix][0].push(p);times[ix][1].push(q)}
  }
 }
 for(const [index,m] of names.entries()){
  let both=0;
  const stats=['prima','revisione'].map(fase=>({seed,family,m,fase,N:set.length,optimal:0,correctStop:0,
   solvable:0,valid:0,extra:0,both:0,visits:0,neurons:0,tokens:0,bufferBytes:0,p50ns:0,p95ns:0}));
  for(const entry of set){
   let okPair=true;
   for(const t of [0,1]){
    const g=t?entry.b:entry.a,o=t?entry.second:entry.first,x=stats[t];
    const y=models[m](g,w,buf);
    const ok=y===o.best;
    okPair=okPair&&ok;
    x.optimal+=ok;x.correctStop+=ok&&y===-1;x.solvable+=o.best!==-1;
    if(y>=0&&isFinite(o.values[y])){x.valid++;x.extra+=o.values[y]-o.price}
    let visits=g.n*g.k;
    if(m==='D'||m==='F'){const info={};continuous(g,w,true,info);visits=info.visits}
    x.visits+=visits;x.neurons+=m==='A'?g.k:visits;
    x.tokens+=['B','E','F'].includes(m)?visits:0;
    x.bufferBytes=m==='B'?buf.byteLength:0;
    if(m!=='A')assert.equal(y,models.B(g,w,buf));
   }
   both+=okPair;
  }
  stats.forEach((s,t)=>{
   const a=times[index][t].sort((a,b)=>a-b);
   s.p50ns=pct(a,.5);s.p95ns=pct(a,.95);s.both=both;
   for(const key of ['visits','neurons','tokens'])s[key]/=set.length;
   rows.push(s);
  });
 }
}
function counter(seed,w){
 const r=rng(seed+922700),x={seed,N:512,relation:0,decision:0,swap:0,control:0,nuisance:0,random:0};
 for(let j=0;j<x.N;j++){
  const cap=int(r,72,89),v=r()-.5;
  const g={m:cap-int(r,1,7),budget:8,n:2,k:2,costs:[1,1,2,2],caps:[cap,100,100,100],v:[v,0,0,0]};
  const h={...g,m:cap+int(r,1,7)};
  const z=(model,t,i)=>latent(model,t.m/100,t.caps[i]/100,t.v[i]);
  for(const m of ['base','random']){
   const yes=z(w[m],g,0)<=0&&z(w[m],h,0)>0;
   x[m==='base'?'relation':'random']+=yes;
  }
  const act=(t,patch)=>continuous(t,w.base,false,null,patch);
  const a=act(g),b=act(h);
  x.decision+=a===0&&b===1;
  x.swap+=a===0&&act(g,{i:0,z:z(w.base,h,0)})===1;
  x.control+=a!==act(g,{i:3,z:z(w.base,h,3)});
  x.nuisance+=a===act({...g,v:g.v.map(()=>r()-.5)})&&b===act({...h,v:h.v.map(()=>r()-.5)});
 }
 probes.push(x);
}
function display(g,ix,w){
 const before={...g,costs:[...g.costs],caps:[...g.caps],v:[...g.v]};
 return {g:before,ix,w};
}
for(const [i,seed] of seeds.entries()){
 const w=restored[i];counter(seed,w);
 for(const long of [false,true]){
  const family=long?'estesa':'breve',r=rng(seed+(long?254100:901500));
  const set=Array.from({length:128},()=>pair(r,long));
  evalBatch(set,w.base,r,seed,family);
  for(const [kind,p] of Object.entries(w)){
   let N=0,success=0,both=0;
   for(const e of set){
    let good=true;
    for(const [g,o] of [[e.a,e.first],[e.b,e.second]]){
     const y=continuous(g,p,false);
     const correct=y===o.best;N++;success+=correct;good=good&&correct;
    }
    both+=good;
   }
   sleep.push({seed,family,kind,N,success,both});
  }
  if(!long&&i<6){
   const e=set.find(e=>e.second.best>=0);
   examples.push({...display(e.a,e.ix,w.base),seed,newCap:e.b.caps[e.ix]});
  }
 }
}
csv('decisioni',rows);csv('riposo',sleep);csv('sonde',probes);
fs.writeFileSync('dati/12-esempi.json',JSON.stringify(examples)+'\n');
console.log(process.version,os.cpus()[0].model,checksum,rows.length);
