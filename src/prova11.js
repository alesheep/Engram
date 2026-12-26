'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict');
const {rng}=require('./rete'),{pretrain,episode,init,decide,feedback,learn,predict}=require('./prova10');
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
const batch=(start,n,sc)=>Array.from({length:n},(_,i)=>prepare(start+i,sc));
const cautious=process.argv.includes('--prudente');
const fitness=(w,set)=>set.reduce((s,d)=>s+((v)=>v.score-(cautious?4*v.early:0))(run(d,'appreso',w)),0)/set.length;
const file=cautious?'dati/11-prudente.json':'dati/11-regolatore.json';
if(process.argv.includes('--train')){
 const train=batch(6001,24,'misto'),val=batch(6101,16,'misto'),r=rng(141414);
 // Regola della 10 come candidato iniziale (12/48), resto casuale.
 let elite=[[-.24999,0,0,0,0,0,1,0,0],...Array.from({length:7},()=>Array.from({length:9},()=>2*r()-1))];
 const candidates=[];
 for(let gen=0;gen<16;gen++){
  const pool=elite.concat(Array.from({length:24},(_,j)=>elite[j%elite.length].map(v=>v+(r()-r())*.8*(1-gen/18))));
  const ranked=pool.map(w=>({w,score:fitness(w,train)})).sort((a,b)=>b.score-a.score);
  elite=ranked.slice(0,5).map(x=>x.w);
  candidates.push(ranked[0]);
 }
 const best=candidates.map(a=>({...a,validation:fitness(a.w,val)})).sort((a,b)=>b.validation-a.validation)[0];
 fs.writeFileSync(file,JSON.stringify(best,null,2)+'\n');console.log(best);
}else{
 const {w}=JSON.parse(fs.readFileSync(file)),out=[];
 const start=cautious?8001:7001;
 for(let seed=start;seed<start+64;seed++){
  const model=pretrain(seed),original=JSON.stringify(model);
  for(const scenario of ['misto','noti','rapido']){
   const set=prepare(seed,scenario,model);
   for(const mode of modes)out.push(run(set,mode,w));
   if(cautious)out.push({...run(set,'appreso',require('../dati/11-regolatore.json').w),mode:'primo'});
  }
  assert.equal(JSON.stringify(model),original);
 }
 fs.writeFileSync(cautious?'dati/11-verifica.csv':'dati/11-apprendimento.csv',[Object.keys(out[0]),...out.map(Object.values)].join('\n')+'\n');
}
