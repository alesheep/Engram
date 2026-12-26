'use strict';
const E8=(()=>{
function rng(seed){
 let x=seed>>>0;
 return ()=>{x^=x<<13;x^=x>>>17;x^=x<<5;return (x>>>0)/4294967296};
}
const vec=n=>new Float64Array(n);
function example(r,n){
 const u=Array.from({length:8},()=>2*r()-1);
 const a=Array.from({length:n},()=>{
  const t=(2*r()-1)*Math.PI;
  return [Math.cos(t),Math.sin(t),.8*r()-.4];
 });
 return {u,a};
}
function sensors(u){
 return u.map((_,i)=>u.reduce((v,x,j)=>{
  let k=i&j;return v+x*((k^(k>>1)^(k>>2))&1?-1:1)
 },0)/Math.sqrt(8));
}
function truth([x,y],a){
 const path=[[x,y]];
 for(const [c,s,h] of a){
  [x,y]=[c*x+(h-s)*y,s*x+c*y];path.push([x,y]);
 }
 return path;
}
// E 3x8, D 2x3, tre matrici 3x3 a partire da 30
function mat(w,o,x,n){
 const y=vec(n);
 for(let i=0;i<n;i++)for(let j=0;j<x.length;j++)y[i]+=w[o++]*x[j];
 return y;
}
function step(w,z,a){
 const y=vec(3);
 for(let k=0;k<3;k++)for(let i=0;i<3;i++)for(let j=0;j<3;j++)
  y[i]+=a[k]*w[30+k*9+i*3+j]*z[j];
 return y;
}
function infer(w,{u,a},q=0,donor=null){
 const round=z=>q<0?z.map(x=>Math.round(x*(-q))/(-q)):q===1?z.map(x=>Math.max(-2,Math.min(2,x))):q?z.map(x=>4*Math.round(Math.max(0,Math.min(1,x/4+.5))*(q-1))/(q-1)-2):z;
 let z=round(mat(w,0,sensors(u),3));
 const states=[z];
 for(let t=0;t<a.length;t++){
  z=round(step(w,z,a[t]));
  if(donor && t+1===Math.floor(a.length/2))z=donor[t+1];
  states.push(z);
 }
 return {states,y:mat(w,24,z,2)};
}
function gradient(w,{u,a},g){
 const x=sensors(u),zs=[mat(w,0,x,3)];
 for(const b of a)zs.push(step(w,zs.at(-1),b));
 const last=zs.at(-1),y=mat(w,24,last,2),target=truth(u,a).at(-1);
 let d=vec(3);
 for(let i=0;i<2;i++)for(let j=0;j<3;j++){
  const e=y[i]-target[i],p=24+3*i+j;
  g[p]+=e*last[j];d[j]+=e*w[p];
 }
 for(let t=a.length-1;t>=0;t--){
  const prev=vec(3);
  for(let k=0;k<3;k++)for(let i=0;i<3;i++)for(let j=0;j<3;j++){
   const p=30+k*9+i*3+j,v=a[t][k]*d[i];
   g[p]+=v*zs[t][j];prev[j]+=v*w[p];
  }
  d=prev;
 }
 for(let i=0;i<3;i++)for(let j=0;j<8;j++)g[8*i+j]+=d[i]*x[j];
}
function train(seed,N=800){
 const r=rng(seed),w=vec(57).map(()=>r()-.5),m=vec(57),v=vec(57);
 for(let t=1;t<=N;t++){
  const g=vec(57);
  for(let b=0;b<24;b++)gradient(w,example(r,Math.floor(r()*3)),g);
  for(let i=0;i<57;i++){
   const d=g[i]/24;
   m[i]=.9*m[i]+.1*d;v[i]=.999*v[i]+.001*d*d;
   w[i]-=.015*m[i]/(1-.9**t)/(Math.sqrt(v[i]/(1-.999**t))+1e-8);
  }
 }
 return w;
}
return {sensors,train,truth,example,mat,rng,infer,gradient};
})();
if(typeof module!=='undefined')module.exports=E8;
