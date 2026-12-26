'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict');
const {rng}=require('../rete'),{pretrain,episode,init,decide,feedback,learn,predict}=require('../prova10');
const modes=['accumulo','sempre','congiunto','appreso'];
function stream(seed,model,scenario){
 const r=rng(seed+3300000),noise=rng(seed+3400000),dur=rng(seed+3500000),coin=rng(seed+3600000);
 const worlds=scenario==='noti'?'ABABAA':'ABACAC',items=[];
 let left=0,rate=0;
 for(const letter of worlds){
  const c='ABC'.indexOf(letter),len=scenario==='rapido'?42+Math.floor(43*dur()):128+Math.floor(97*dur());
  for(let i=0;i<len;i++){
   if(left--<=0){rate=[.02,.08,.20,.30][Math.floor(noise()*4)];left=39+Math.floor(noise()*81)}
   const {f,labels}=episode(r,model.w);
   const target=labels[c],y=target^+(coin()<rate);
   items.push({f,target,y,c});
  }
 }
 return items;
}
// Il vettore del regolatore usa solo i riscontri già disponibili, incluso quello corrente.
function signal(history){
 const out=[1];
 for(const n of [12,48]){
  let a=0,b=0,both=0;
  const corr=Array(7).fill(0);
  for(let i=history.length-n;i<history.length;i++){
   const {f,y,bad}=history[i];
   a+=bad[0];b+=bad[1];both+=bad[0]*bad[1];
   const sign=(2*y-1)*(bad[0]+bad[1])/2;
   for(let j=0;j<7;j++)corr[j]+=sign*f[j];
  }
  out.push(Math.min(a,b)/n,both/n,Math.abs(a-b)/n,Math.hypot(...corr)/n);
 }
 return out;
}
function prepare(seed,scenario,model=pretrain(seed)){
 const items=stream(seed,model,scenario),history=[];
 for(const item of items){
  const {f,y}=item;
  history.push({f,y,bad:model.heads.map(h=>+(predict(h,f)!==y))});
  if(history.length>48)history.shift();
  if(history.length===48)item.x=signal(history);
 }
 return {seed,scenario,model,items};
}
function run(set,mode,w){
 const {seed,scenario,model,items}=set;
 // Per il regolatore appreso usiamo il selettore della 10 senza il suo meccanismo di scrittura.
 const s=init(model,mode==='appreso'?'accumulo':mode);
 let hit=0,nC=0,hitC=0,writes=0,known=0,early=0;
 for(let i=0;i<items.length;i++){
  const item=items[i],{c,target,f,y,x}=item,ans=decide(s,f);
  const ok=+(ans.choice===target);hit+=ok;
  if(c===2){nC++;hitC+=ok}
  const before=s.heads.length;
  let count=feedback(s,f,ans,ans.choice===y);
  if(mode==='appreso'&&x&&predict(w,x)){
   if(s.heads.length===2){
    s.heads.push(Array(7).fill(0));
    for(let k=i-47;k<=i;k++)learn(s.heads[2],items[k]);
    count=48;
   }else{learn(s.heads[2],item);count=1}
  }
  if(!nC&&s.heads.length>before)early++;
  writes+=count;if(c!==2)known+=count;
 }
 const n=items.length;
 return {seed,scenario,mode,n,hit,nC,hitC,writes,known,early,score:(100*hit-5*writes)/n};
}
function measure(start,n){
 const sums=Array.from({length:48},()=>[]);
 for(let i=0;i<n;i++){
 const a=prepare(start+i,'misto');
 for(let k=1;k<=48;k++)sums[k-1].push(run(a,'appreso',[-(k-.5)/48,0,0,0,0,0,1,0,0]).score);
 }
 return sums;
}
const mean=a=>a.reduce((x,y)=>x+y)/a.length;
const val=measure(6101,16).map(mean),k=val.indexOf(Math.max(...val));
console.log(k+1,val[k]);
const scores=measure(8001,64)[k];
console.log(mean(scores));fs.writeFileSync('dati/revisione11.json',JSON.stringify(scores))
