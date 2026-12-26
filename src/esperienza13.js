'use strict';
const {rng}=require('./rete'),{int,train,latent}=require('./motore12');
const R=32,S=128,L=12,T=1024,price=72;
function permutation(r,n){
 const a=Array.from({length:n},(_,i)=>i);
 for(let i=n-1;i>0;i--){
  const j=int(r,0,i);[a[i],a[j]]=[a[j],a[i]];
 }
 return a;
}
function topology(seed){
 const r=rng(seed*311+2933),pool=permutation(r,S).slice(0,96);
 const routes=Array.from({length:R},()=>permutation(r,96).slice(0,L).map(i=>pool[i]));
 const order=permutation(r,S),swap=Array.from({length:S},(_,i)=>i);
 for(let i=0;i<32;i+=2){const a=order[i],b=order[i+1];swap[a]=b;swap[b]=a}
 return [routes,routes.map(route=>route.map(i=>swap[i]))];
}
function incidence(routes){
 const w=new Float64Array(R*S);
 routes.forEach((path,j)=>path.forEach(i=>w[i*R+j]=1));
 return w;
}
function brain(){
 return {w:new Float64Array(R*S),seen:new Uint32Array(S)};
}
function copy(b){return {w:b.w.slice(),seen:b.seen.slice()}}
function serialize(b){return JSON.stringify({w:[...b.w],seen:[...b.seen]})}
function restore(raw){
 const {w,seen}=JSON.parse(raw);
 return {w:Float64Array.from(w),seen:Uint32Array.from(seen)};
}
// Apprendimento lineare con regola delta normalizzata dai cambiamenti osservati.
function update(b,oldX,newX,oldY,newY){
 let norm=0;
 const idx=[],dx=[];
 for(let i=0;i<S;i++){
  const d=newX[i]-oldX[i];
  if(d){idx.push(i*R);dx.push(d);norm+=d*d;b.seen[i]++}
 }
 if(!norm)return;
 for(let j=0;j<R;j++){
  let e=newY[j]-oldY[j];
  for(let k=0;k<idx.length;k++)e-=dx[k]*b.w[idx[k]+j];
  for(let k=0;k<idx.length;k++){
   const h=idx[k]+j;
   b.w[h]=Math.max(0,Math.min(1,b.w[h]+dx[k]*e/norm));
  }
 }
}
function sums(routes,x){return routes.map(route=>route.reduce((a,i)=>a+x[i],0))}
function history(seed,routes){
 const r=rng(seed*1237+467),b=brain(),saved={0:copy(b)};
 for(let t=1;t<=1024;t++){
  const x=Uint8Array.from({length:S},()=>int(r,2,8)),next=x.slice();
  const i=int(r,0,S-1);next[i]+=r()<.5?-1:1;
  if(r()<.5)next[(i+int(r,1,S-1))%S]+=r()<.5?-1:1;
  update(b,x,next,sums(routes,x),sums(routes,next));
  if([64,256,1024].includes(t))saved[t]=copy(b);
 }
 const mix=brain(),perm=permutation(r,S);
 perm.forEach((from,i)=>{
  mix.w.set(b.w.subarray(from*R,(from+1)*R),i*R);mix.seen[i]=b.seen[from];
 });
 return {...saved,mix};
}
function sequence(seed){
 const r=rng(seed*1913+718),cap=()=>r()<.07?int(r,30,49):int(r,50,90);
 let costs=Uint8Array.from({length:S},()=>int(r,1,9)),caps=Uint8Array.from({length:S},cap);
 const frames=[{costs,caps}];
 for(let t=1;t<=T;t++){
  costs=costs.slice();caps=caps.slice();
  const n=int(r,1,4),chosen=new Set();
  while(chosen.size<n)chosen.add(int(r,0,S-1));
  for(const i of chosen){
   const kind=int(r,0,2);
   if(kind!==1)costs[i]=1+(costs[i]-1+int(r,1,8))%9;
   if(kind!==0){let a;do{a=cap()}while(a===caps[i]);caps[i]=a}
  }
  frames.push({costs,caps});
 }
 return frames;
}
// Il simulatore offre un servizio di ispezione per via. Il selettore non legge la topologia.
function inspector(paths,w,dist){
 return (x,j,costs,values,format)=>{
  let cost=0,z=-Infinity;
  for(const i of paths[j]){
   cost+=x.costs[i];
   z=Math.max(z,format==='vero'?50-x.caps[i]:latent(w,.5,x.caps[i]/100,dist[i]));
  }
  costs[j]=cost;
  values[j]=format==='bit'?+(z>0):format==='q8'?Math.max(0,Math.min(255,Math.round((z+6)*255/12))):z;
 };
}
function choose(costs,values,format){
 let best=-1,min=price+1;
 const threshold=format==='q8'?127:0;
 for(let j=0;j<R;j++)if(values[j]<=threshold&&costs[j]<min){min=costs[j];best=j}
 return best;
}
function env(seed){
 const paths=topology(seed),w=train(seed).replay,r=rng(seed*703+163),dist=Array.from({length:S},()=>r()-.5);
 return {paths,inspect:paths.map(p=>inspector(p,w,dist)),indices:paths.map(incidence),frames:sequence(seed)};
}
function selector(b,old,x,flag,cautious){
 flag.fill(0);
 for(let i=0;i<S;i++)if(old.costs[i]!==x.costs[i]||old.caps[i]!==x.caps[i]){
  if(cautious&&b.seen[i]<4){flag.fill(1);return}
  for(let j=0;j<R;j++)if(b.w[i*R+j]>=.5)flag[j]=1;
 }
}
function consolidate(b,events,episode,method){
 const [x,y,a,z]=episode;
 let bound=0;
 for(let i=0;i<S;i++)bound+=Math.abs(x[i]-y[i]);
 for(let j=0;j<R;j++)if(Math.abs(a[j]-z[j])>bound){
  events.length=0;return [0,1];
 }
 update(b,...episode);
 if(method==='filtro')return [1,0];
 const n=Math.min(4,events.length);
 for(let i=0;i<n;i++){
  const prior=events[events.length-1-Math.floor(i*events.length/n)];
  update(b,...(method==='ripeti'?episode:prior));
 }
 events.push(episode);if(events.length>16)events.shift();
 return [1+n,0];
}
const options={
 completo:{full:true},indice:{oracle:true},vuoto:{h:0},breve:{h:64},medio:{h:256},
 prudente:{h:256,cautious:true},esperto:{},mescolato:{h:'mix'},
 verifica:{audit:true},revisione:{audit:true,adapt:true},otto:{format:'q8'},uno:{format:'bit'}
};
function run(env,hist,change,mode,observe,checkpoint){
 const cfg=options[mode],format=cfg.format||'real';
 let b=copy(hist[cfg.h??1024]),costs=new Uint16Array(R),values=format==='real'?new Float64Array(R):new Uint8Array(R);
 const flag=new Uint8Array(R);
 let events=[],updates=0,rejected=0;
 let auditX=env.frames[0].costs,auditY,checksum=0,steps=0;
 for(let t=0;t<=T;t++){
  const phase=+(change&&t>T/2),x=env.frames[t],read=env.inspect[phase];
  const audit=cfg.audit&&t%8===0;
  if(t===0||cfg.full||audit||(cfg.oracle&&change&&t===T/2+1))flag.fill(1);
  else{
   if(cfg.oracle)b.w=env.indices[phase];
   selector(b,env.frames[t-1],x,flag,cfg.cautious);
  }
  let count=0;
  for(let j=0;j<R;j++)if(flag[j]){read(x,j,costs,values,format);count++}
  if(audit){
   if(t&&cfg.adapt){
    if(cfg.memory){
     const [u,r]=consolidate(b,events,[auditX,x.costs,auditY,costs.slice()],mode);
     updates+=u;rejected+=r;
    }else{update(b,auditX,x.costs,auditY,costs);updates++}
   }
   auditX=x.costs;auditY=costs.slice();
  }
  const action=choose(costs,values,format);checksum+=action;steps+=count;
  if(observe&&t)observe(t,action,count,costs,values,flag,b,format,updates,rejected);
  if(checkpoint&&t===T/2){
   const q=checkpoint(JSON.stringify([serialize(b),[...costs],[...values],[...auditX],[...auditY],events.map(e=>e.map(a=>[...a]))]));
   const [memory,c,v,ax,ay,history]=JSON.parse(q);
   events=history.map(e=>e.map((a,i)=>i<2?Uint8Array.from(a):Uint16Array.from(a)));
   b=restore(memory);costs=Uint16Array.from(c);values=Float64Array.from(v);
   auditX=Uint8Array.from(ax);auditY=Uint16Array.from(ay);
  }
 }
 return {steps,checksum,b,updates,rejected};
}
module.exports={R,S,L,T,history,serialize,restore,choose,env,options,run};
