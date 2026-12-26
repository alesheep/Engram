'use strict';
const {rng}=require('./rete');
const int=(r,a,b)=>a+Math.floor((b-a+1)*r());
const init=r=>Array.from({length:4},()=>r()-.5);
// Un neurone apprende il margine fra carico e portata con un distrattore.
function latent(w,m,c,v){return w[0]*m+w[1]*c+w[2]*v+w[3]}
function sample(r){
 let m,c;
 do{m=int(r,10,95);c=int(r,1,100)}while(m>65&&c>65);
 return [m/100,c/100,r()-.5,+(m>c)];
}
function learn(w,[m,c,v,y],rate){
 const d=rate*(y-1/(1+Math.exp(-latent(w,m,c,v))));
 w[0]+=m*d;w[1]+=c*d;w[2]+=v*d;w[3]+=d;
}
function train(seed){
 const r=rng(seed),w=init(r),random=w.slice(),stored=[];
 for(let i=0;i<4096;i++){
  const t=sample(r);stored.push(t);learn(w,t,.45/(1+i/800));
 }
 const replay=w.slice(),dream=w.slice(),q=rng(seed+112000);
 for(let i=0;i<2048;i++){
  const a=stored[int(q,0,stored.length-1)];
  const m=int(q,10,95)/100,c=int(q,1,100)/100,v=q()-.5;
  const rate=.08/(1+i/512);
  learn(replay,a,rate);
  learn(dream,[m,c,v,+(latent(w,m,c,v)>0)],rate);
 }
 return {random,base:w,replay,dream};
}
// Ogni corridoio è una sequenza di archi su un grafo a rami disgiunti.
// Tutte le strade iniziano allo stesso bivio dopo il tratto comune.
function world(r,long,width){
 const m=long?int(r,72,93):int(r,18,59);
 const k=width||(long?16:6),n=long?48:8;
 const costs=new Uint8Array(k*n),caps=new Uint8Array(k*n),v=new Float64Array(k*n);
 const budget=int(r,4*n,8*n);
 for(let j=0;j<k;j++){
  const fail=r()<.66?int(r,0,n-1):-1;
  for(let i=0;i<n;i++){
   const h=j*n+i;
   costs[h]=int(r,1,9);v[h]=r()-.5;
   caps[h]=i===fail?int(r,1,m-1):int(r,m,100);
  }
 }
 return {m,k,n,costs,caps,v,budget};
}
function truth(g){
 let best=-1,price=Infinity;
 const values=[];
 for(let j=0;j<g.k;j++){
  let valid=true,cost=0;
  for(let i=j*g.n;i<(j+1)*g.n;i++){
   if(g.caps[i]<g.m)valid=false;
   cost+=g.costs[i];
  }
  values.push(valid&&cost<=g.budget?cost:Infinity);
  if(values[j]<price){best=j;price=cost}
 }
 return {best,price,values};
}
function pair(r,long,width){
 let a,first;
 do{a=world(r,long,width);first=truth(a)}while(first.best<0);
 const b={...a,caps:a.caps.slice()},ix=first.best*a.n+int(r,0,a.n-1);
 b.caps[ix]=a.m-int(r,1,Math.min(a.m-1,15));
 return {a,b,ix,first,second:truth(b)};
}
// A: portata minima per ramo, poi una valutazione per ramo.
function direct(g,w){
 let best=-1,price=g.budget+1;
 for(let j=0;j<g.k;j++){
  let min=101,h=0,cost=0;
  for(let i=j*g.n;i<(j+1)*g.n;i++){
   if(g.caps[i]<min){min=g.caps[i];h=i}
   cost+=g.costs[i];
  }
  const z=latent(w,g.m/100,min/100,g.v[h]);
  if(z<=0&&cost<price){best=j;price=cost}
 }
 return best;
}
// B: token 1..9 par traversée, 0 pour un échec. La seconde passe lit le plan.
function tokens(g,w,buf){
 for(let i=0;i<g.caps.length;i++){
  const z=latent(w,g.m/100,g.caps[i]/100,g.v[i]);
  buf[i]=z>0?0:g.costs[i];
 }
 let best=-1,price=g.budget+1;
 for(let j=0;j<g.k;j++){
  let valid=true,cost=0;
  for(let i=j*g.n;i<(j+1)*g.n;i++){
   const t=buf[i];cost+=t;if(!t)valid=false;
  }
  if(valid&&cost<price){price=cost;best=j}
 }
 return best;
}
// C/D: ricorrenza su rischio massimo e costo, con o senza potatura.
function continuous(g,w,prune,info,patch){
 let best=-1,price=g.budget+1,count=0;
 for(let j=0;j<g.k;j++){
  let risk=-Infinity,cost=0;
  for(let i=j*g.n;i<(j+1)*g.n;i++){
   const z=patch&&patch.i===i?patch.z:latent(w,g.m/100,g.caps[i]/100,g.v[i]);
   risk=Math.max(risk,z);cost+=g.costs[i];count++;
   if(prune&&(risk>0||cost>=price))break;
  }
  if(risk<=0&&cost<price){price=cost;best=j}
 }
 if(info)info.visits=count;
 return best;
}
function symbolic(g,w,prune){
 let best=-1,price=g.budget+1;
 for(let j=0;j<g.k;j++){
  let cost=0,ok=true;
  for(let i=j*g.n;i<(j+1)*g.n;i++){
   const t=latent(w,g.m/100,g.caps[i]/100,g.v[i])>0?0:g.costs[i];
   cost+=t;if(!t)ok=false;
   if(prune&&(!ok||cost>=price))break;
  }
  if(ok&&cost<price){price=cost;best=j}
 }
 return best;
}
const models={A:direct,B:tokens,C:(g,w)=>continuous(g,w,false),D:(g,w)=>continuous(g,w,true),E:(g,w)=>symbolic(g,w,false),F:(g,w)=>symbolic(g,w,true)};
module.exports={int,train,pair,truth,latent,continuous,models};
