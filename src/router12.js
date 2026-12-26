'use strict';
// Verifica esplorativa. Il modulo impara a prevedere se un ramo può ancora
// migliorare il costo del piano corrente, senza leggere i costi futuri.
const {rng}=require('./rete'),{int,train,pair,latent,models}=require('./motore12');
const fs=require('node:fs'),assert=require('node:assert/strict');
function fit(seed){
 const r=rng(seed+7300100),w=[0,0,0,0];
 for(let k=0;k<12000;k++){
  const n=8*int(r,1,5),budget=int(r,0,10*n);
  let cost=0;
  for(let i=0;i<n;i++)cost+=int(r,1,9);
  const x=[1,budget/48,n/8,budget/n],p=x.reduce((s,v,j)=>s+v*w[j],0);
  const d=.08*(+(cost<=budget)-1/(1+Math.exp(-p)))/(1+k/4000);
  for(let j=0;j<w.length;j++)w[j]+=d*x[j];
 }
 return w;
}
function route(g,w,h,cut,report){
 let best=-1,price=g.budget+1,visits=0,gates=0;
 for(let j=0;j<g.k;j++){
  let cost=0,z=-Infinity;
  for(let i=j*g.n;i<(j+1)*g.n;i++){
   z=Math.max(z,latent(w,g.m/100,g.caps[i]/100,g.v[i]));
   cost+=g.costs[i];visits++;
   if(z>0||cost>=price)break;
   const n=(j+1)*g.n-i-1;
   if(cut!==null&&n&&n%8===0){
    const rem=price-cost-1;gates++;
    if(h[0]+h[1]*rem/48+h[2]*n/8+h[3]*rem/n<cut){cost=Infinity;break}
   }
  }
  if(z<=0&&cost<price){best=j;price=cost}
 }
 if(report){report.visits+=visits;report.gates+=gates}
 return best;
}
const rows=[],clock=process.hrtime.bigint;
let digest=0;
for(let seed=14001;seed<=14032;seed++){
 const r=rng(seed+420000),w=train(seed).replay,h=fit(seed);
 const set=Array.from({length:128},()=>pair(r,true,64)).flatMap(e=>[[e.a,e.first.best],[e.b,e.second.best]]);
 const cuts=[null,-4,-2,0],times=cuts.map(()=>[]);
 for(let rep=0;rep<10;rep++)for(const [g] of set){
  const shift=int(r,0,3);
  for(let j=0;j<4;j++){
   const k=(j+shift)%4,c=cuts[k];
   const start=clock(),y=route(g,w,h,c),end=clock();
   digest+=y;
   if(rep>=3)times[k].push(Number(end-start));
  }
 }
 cuts.forEach((cut,k)=>{
  const report={visits:0,gates:0};let optimal=0;
  for(const [g,goal] of set){
   const y=route(g,w,h,cut,report);
   if(cut===null)assert.equal(y,models.D(g,w));
   optimal+=y===goal;
  }
  const timesK=times[k].sort((a,b)=>a-b);
  rows.push([seed,cut??'off',set.length,optimal,report.visits,report.gates,timesK[timesK.length/2-1],timesK[Math.ceil(timesK.length*.95)-1],...h]);
 });
}
fs.writeFileSync('dati/12-router.csv','seed,cut,n,optimal,visits,gates,p50ns,p95ns,bias,budget,remaining,ratio\n'+rows.join('\n')+'\n');
console.log(digest);
