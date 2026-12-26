'use strict';
const fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const assert=require('node:assert/strict'),E=require('./rete');
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const predict=(h,f)=>+(dot(h,f)>0);
function learn(h,{f,y}){
 const delta=y-1/(1+Math.exp(-dot(h,f)));
 for(let j=0;j<h.length;j++)h[j]+=.35*delta*f[j];
}
// Stessa sequenza casuale e stesse caratteristiche della 09.
function episode(r,w){
 const e=E.example(r,8); E.example(r,8);
 const [x,y]=E.truth(e.u,e.a).at(-1),z=[...E.infer(w,e).states.at(-1)];
 const p=[r()*2-1,r()*2-1],q=[r()*2-1,r()*2-1];
 const d=p.map((v,i)=>v-q[i]),b=(dot(p,p)-dot(q,q))/2;
 return {f:z.map(v=>v*d[0]).concat(z.map(v=>v*d[1]),-b),
  labels:[[x,y],[-x,y],[x,-y]].map(pos=>+(dot(d,pos)>b))};
}
function pretrain(seed){
 const w=E.train(seed),heads=[];
 for(let i=0;i<2;i++){
  const r=E.rng(seed+200000+100000*i),h=i?[...heads[0]]:Array(7).fill(0);
  for(let j=0;j<256;j++){const {f,labels}=episode(r,w);learn(h,{f,y:labels[i]})}
  heads.push(h);
 }
 if(seed===4001)assert.deepEqual(heads[0],require('../dati/esempio09.json').base);
 return {w:[...w],heads};
}
function world(seed,model,sequence){
 const r=E.rng(seed+1300000),dur=E.rng(seed+1400000),noise=E.rng(seed+1500000);
 return [...sequence].map(letter=>{
  const c='ABC'.indexOf(letter);
  return Array.from({length:128+Math.floor(97*dur())},()=>{
   const {f,labels}=episode(r,model.w);
   return {f,c,target:labels[c],coin:noise()};
  });
 });
}
function init(model,mode){
 const heads=structuredClone(model.heads);
 if(mode==='sempre')heads.push(Array(7).fill(0));
 return {mode,heads,active:0,adv:[0,0,0],history:[],errors:[0,0]};
}
// Solo il riferimento informato riceve il contesto.
function decide(s,f,oracle){
 const index=s.mode==='informato'?oracle:s.active;
 const votes=s.heads.map(h=>predict(h,f));
 return {index,votes,choice:votes[index]};
}
function feedback(s,f,{votes,choice},success){
 const y=success?choice:1-choice,rec={f,y};
 const {mode,heads,history,errors}=s;
 if(mode==='continuo'){learn(heads[0],rec);return 1}
 if(mode==='fisso'||mode==='informato')return 0;
 for(let j=0;j<votes.length;j++){
  const gain=+(votes[j]===y)-+(votes[s.active]===y);
  s.adv[j]=Math.max(0,s.adv[j]+gain);
 }
 if(Math.max(...s.adv)>=(mode==='immediato'?1:3)){
  s.active=s.adv.indexOf(Math.max(...s.adv));s.adv.fill(0);
 }
 if(mode==='sempre'){learn(heads[2],rec);return 1}
 const joint=mode==='congiunto';
 if(!joint&&mode!=='selettivo')return 0;
 const window=joint?48:32;
 rec.bad=[+(votes[0]!==y),+(votes[1]!==y)];
 history.push(rec);
 const old=history.length>window?history.shift().bad:[0,0];
 for(let i=0;i<2;i++)errors[i]+=rec.bad[i]-old[i];
 const shared=history.reduce((a,x)=>a+x.bad[0]*x.bad[1],0);
 if(history.length<window||(joint?shared<12:Math.min(...errors)<9))return 0;
 if(heads.length===2){
  heads.push(Array(7).fill(0));
  for(const item of history)learn(heads[2],item);
  return window;
 }
 learn(heads[2],rec);return 1;
}
module.exports={pretrain,episode,init,decide,feedback,learn,predict};
if(require.main===module){
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'engram10-'));
const rows=[],trace=[];
function run(seed,model,blocks,scenario,noise,mode,restart=false,record=false){
 let s=init(model,mode),clock=0;
 const results=[];
 blocks.forEach((block,i)=>{
  if(restart&&(i===2||i===4)){
   const file=path.join(dir,'checkpoint.json');
   fs.writeFileSync(file,JSON.stringify({s,w:model.w}));
   const restored=JSON.parse(fs.readFileSync(file));
   assert.deepEqual(restored.w,model.w);s=restored.s;
  }
  let correct=0,right=0,streak=0,delay=null,switches=0,writes=0,opened=0;
  const c=block[0].c;
  block.forEach(({f,target,coin},j)=>{
   const response=decide(s,f,mode==='informato'?c:undefined);
   const ok=response.choice===target,flip=coin<noise;
   const good=response.index===c;
   correct+=ok;right+=good;streak=good?streak+1:0;
   if(streak===3&&delay===null)delay=j-2;
   const old=s.active,n=s.heads.length;
   const updates=feedback(s,f,response,ok!==flip);
   switches+=old!==s.active;writes+=updates;opened+=s.heads.length>n;
   if(record)trace.push([++clock,c,response.index,+ok,+flip,...s.errors,updates,s.history.reduce((a,x)=>a+x.bad[0]*x.bad[1],0)]);
  });
  const size=block.length;
  results.push([seed,scenario,noise,mode,i+1,'ABC'[c],size,correct,right,
   delay??size,+(delay===null),switches,writes,opened]);
 });
 if(mode!=='continuo')assert.deepEqual(s.heads.slice(0,2),model.heads);
 return {results,s};
}
function csv(file,header,data){
 fs.writeFileSync('dati/'+file+'.csv',header+'\n'+data.join('\n')+'\n');
}
try{
 const second=process.argv.includes('--verifica'),start=second?5001:4001;
 for(let seed=start;seed<start+64;seed++){
  const model=pretrain(seed),original=JSON.stringify(model);
  const blocks=world(seed,model,'ABACAC');
  const stable=world(seed,model,'AAA');
  for(const [name,set,levels] of [['ABA',blocks.slice(0,3),[0,.05,.15]],['AAA',stable,[.05]],['ABACAC',blocks,[.05]]]){
   for(const noise of levels)for(const mode of ['fisso','immediato','accumulo','continuo','informato','selettivo','sempre',...(second?['congiunto']:[])]){
    if(name==='ABACAC'&&mode==='informato')continue;
    const record=name==='ABACAC'&&seed===start&&mode===(second?'congiunto':'selettivo');
    const out=run(seed,model,set,name,noise,mode,false,record);
    rows.push(...out.results);
    if(['accumulo','selettivo','congiunto'].includes(mode))
     assert.deepEqual(run(seed,model,set,name,noise,mode,true),out);
   }
  }
  assert.equal(JSON.stringify(model),original);
 }
 csv(second?'10-verifica':'10','seed,scenario,rumore,strategia,blocco,mondo,n,corrette,contesto,attesa,censura,cambi,aggiornamenti,creazioni',rows);
 csv(second?'10-traccia-verifica':'10-traccia','passo,mondo,lettore,corretto,feedback_invertito,errori_A,errori_B,aggiornamenti,comuni',trace);
}finally{fs.rmSync(dir,{recursive:true})}
}
