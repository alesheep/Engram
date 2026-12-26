'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),E=require('./rete');
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const norm=a=>Math.sqrt(dot(a,a));
const diff=(a,b)=>norm(a.map((x,i)=>x-b[i]));
const state=(w,e)=>E.infer(w,e).states.at(-1);
function episode(r,w,init,scale){
 const e=E.example(r,8),other=E.example(r,8);
 for(let i=2;i<8;i++){e.u[i]*=scale;other.u[i]*=scale}
 const xy=E.truth(e.u,e.a).at(-1);
 const p=[r()*2-1,r()*2-1],q=[r()*2-1,r()*2-1];
 const d=p.map((x,i)=>x-q[i]),b=(dot(p,p)-dot(q,q))/2;
 const label=x=>+(dot(d,x)>b);
 return {e,d,b,A:label(xy),B:label([-xy[0],xy[1]]),vero:xy,stato:state(w,e),
 casuale:state(init,e),scambio:state(w,other),sensori:E.sensors(e.u)};
}
function features(z,t){return [...z].map(x=>x*t.d[0]).concat([...z].map(x=>x*t.d[1]),-t.b)}
function update(h,t,z,goal){
 const f=features(z,t),delta=t[goal]-1/(1+Math.exp(-dot(h,f)));
 for(let j=0;j<h.length;j++)h[j]+=.35*delta*f[j];
}
function predictions(h,test,key,w){
 return test.map(t=>+(dot(h,features(w?state(w,t.e):t[key],t))>0));
}
const score=(p,test,k)=>p.filter((x,i)=>x===test[i][k]).length/test.length;
// Derivata della log-verosimiglianza rispetto all'ultimo stato, poi BPTT.
function grad(w,t,h){
 const zs=E.infer(w,t.e).states,z=zs.at(-1),f=features(z,t);
 const delta=t.B-1/(1+Math.exp(-dot(h,f)));
 let d=[0,1,2].map(i=>delta*(t.d[0]*h[i]+t.d[1]*h[i+3]));
 const g=new Float64Array(57);
 for(let i=7;i>=0;i--){
  const prev=[0,0,0];
  for(let k=0;k<3;k++)for(let a=0;a<3;a++)for(let b=0;b<3;b++){
   const j=30+k*9+3*a+b,v=d[a]*t.e.a[i][k];
   g[j]+=v*zs[i][b];prev[b]+=v*w[j];
  }
  d=prev;
 }
 for(let a=0;a<3;a++)for(let b=0;b<8;b++)g[8*a+b]=d[a]*t.sensori[b];
 return {z,g};
}
function check(w,t,h){
 const {g}=grad(w,t,h),loss=()=>-Math.log1p(Math.exp((1-2*t.B)*dot(h,features(state(w,t.e),t))));
 for(let i=0;i<57;i++){
  const v=w[i];w[i]=v+1e-6;const a=loss();w[i]=v-1e-6;
  assert.ok(Math.abs((a-loss())/2e-6-g[i])<1e-6);w[i]=v;
 }
}
const tr=[],pl=[];
for(let seed=4001;seed<=4064;seed++){
 const w=E.train(seed),init=E.train(seed,0);
 function sample(offset,n,scale=1){
  const r=E.rng(seed+offset);
  return Array.from({length:n},()=>episode(r,w,init,scale));
 }
 const train=sample(200000,256),next=sample(300000,256);
 function balanced(scale){
  const r=E.rng(seed+scale*400000),counts=[0,0],out=[];
  while(out.length<512){
   const t=episode(r,w,init,scale);
   if(counts[t.A]<256){counts[t.A]++;out.push(t)}
  }
  return out;
 }
 const test=balanced(1),strong=balanced(2);
 let base;
 for(const key of ['stato','casuale','scambio','sensori','vero']){
  const h=Array(2*train[0][key].length+1).fill(0);
  train.forEach((t,i)=>{
   update(h,t,t[key],'A');
   if([16,64,256].includes(i+1))tr.push([seed,key,i+1,...[test,strong].map(set=>score(predictions(h,set,key),set,'A'))]);
  });
  if(key==='stato')base=h;
 }
 if(seed===4001)check(w,next[0],base);
 const old=predictions(base,test,'stato');
 for(const mode of ['fermo','lettore','ripasso','separato','interna','errato','solo_rete']){
  const h=base.slice(),weights=w.slice();
  if(mode!=='fermo')next.forEach((t,i)=>{
   if(mode==='ripasso' && i%2){update(h,train[i],train[i].stato,'A');return}
   if(mode==='interna'||mode==='solo_rete'){
    const {z,g}=grad(weights,t,h),lr=.003/Math.max(1,norm(g)/3);
    if(mode==='interna')update(h,t,z,'B');
    for(let j=0;j<57;j++)weights[j]+=lr*g[j];
   }else update(h,t,t.stato,'B');
  });
  const now=predictions(h,test,'stato',weights);
  const path=require('node:path').join(require('node:os').tmpdir(),'engram09-'+process.pid+'.json');
  const record=JSON.stringify({seed,mode,weights:[...weights],h,base,original:[...w]});
  fs.writeFileSync(path,record);
  const saved=JSON.parse(fs.readFileSync(path));
  assert.deepEqual(predictions(saved.h,test,'stato',saved.weights),now);
  assert.deepEqual(predictions(saved.base,test,'stato',saved.original),old);
  const a=score(mode==='separato'?old:now,test,'A'),b=score(mode==='errato'?old:now,test,'B');
  pl.push([seed,mode,a,b,score(old,test,'A')-a,diff(h,base),diff(weights,w),test.reduce((s,t)=>s+t.B,0)/512]);
  if(seed===4001&&mode==='interna')fs.writeFileSync('dati/esempio09.json',record+'\n');
 }
}
fs.unlinkSync(require('node:path').join(require('node:os').tmpdir(),'engram09-'+process.pid+'.json'));
function csv(name,header,rows){
 assert.ok(!JSON.stringify(rows).includes('null'));
 fs.writeFileSync('dati/'+name+'.csv',header+'\n'+rows.join('\n')+'\n');
}
csv('09-trasferimento','seed,modello,n,standard,forte',tr);
csv('09-plasticita','seed,modello,A,B,perdita_A,delta_lettore,delta_rete,quota_B1',pl);
