'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict');
const {rng}=require('./rete'),{int,train,pair,latent,models}=require('./motore12');
// Identica decisione di C/D, senza contatori, controlli per trapianto o oggetti di diagnostica.
function fast(g,w,prune){
 let best=-1,price=g.budget+1;
 for(let j=0;j<g.k;j++){
  let risk=-Infinity,cost=0;
  for(let i=j*g.n;i<(j+1)*g.n;i++){
   risk=Math.max(risk,latent(w,g.m/100,g.caps[i]/100,g.v[i]));
   cost+=g.costs[i];
   if(prune&&(risk>0||cost>=price))break;
  }
  if(risk<=0&&cost<price){price=cost;best=j}
 }
 return best;
}
function workspace(g){
 return {tokens:new Uint8Array(g.caps.length),cost:new Uint16Array(g.k),
  margin:new Float64Array(g.k),blocked:new Uint8Array(g.k)};
}
function incremental(g,w,buf,index,analog){
 const start=index<0?0:Math.floor(index/g.n),end=index<0?g.k:start+1;
 for(let j=start;j<end;j++){
  let max=-Infinity,cost=0,blocked=0;
  for(let i=j*g.n;i<(j+1)*g.n;i++){
   const z=latent(w,g.m/100,g.caps[i]/100,g.v[i]);
   if(analog)max=Math.max(max,z);else blocked|=+(z>0);
   cost+=g.costs[i];
  }
  buf.cost[j]=cost;
  if(analog)buf.margin[j]=max;else buf.blocked[j]=blocked;
 }
 let best=-1,price=g.budget+1;
 for(let j=0;j<g.k;j++){
  if((analog?buf.margin[j]<=0:!buf.blocked[j])&&buf.cost[j]<price){
   price=buf.cost[j];best=j;
  }
 }
 return best;
}
function locate(g,a){
 // Contratto del test: cambia esattamente una portata.
 for(let i=0;i<g.caps.length;i++)if(g.caps[i]!==a.caps[i])return i;
 throw Error('Nessuna variazione');
}
const methods={A:models.A,B:(g,w,b)=>models.B(g,w,b.tokens),
 C:(g,w)=>fast(g,w,false),D:(g,w)=>fast(g,w,true),E:models.E,F:models.F,
 G:(g,w,b,ix)=>incremental(g,w,b,ix,true),H:(g,w,b,ix)=>incremental(g,w,b,ix,false),
 I:(g,w,b,ix,a)=>incremental(g,w,b,ix<0?-1:locate(g,a),true),
 J:(g,w,b,ix,a)=>incremental(g,w,b,ix<0?-1:locate(g,a),false)};
const names=Object.keys(methods),clock=process.hrtime.bigint,rows=[];
let check=0;
function bench(e,fn,w,b,t,save){
 const a=clock(),p=fn(e.a,w,b,-1,e.a),mid=clock(),q=fn(e.b,w,b,e.ix,e.a),z=clock();
 check+=p+q;
 if(save){t[0].push(Number(mid-a));t[1].push(Number(z-mid));t[2].push(Number(z-a))}
}
function batch(seed,w,family,width){
 const r=rng(seed+width*35000+2400000),set=Array.from({length:128},()=>pair(r,width!==6,width));
 const b=workspace(set[0].a),times=names.map(()=>[[],[],[]]);
 for(let rep=0;rep<10;rep++)for(const e of set){
  const shift=int(r,0,9),dir=r()<.5?1:-1;
  for(let i=0;i<10;i++){
   const j=(shift+i*dir+10)%10;
   bench(e,methods[names[j]],w,b,times[j],rep>=3);
  }
 }
 for(const [j,m] of names.entries()){
  let first=0,second=0,both=0;
  for(const e of set){
   const fn=methods[m],p=fn(e.a,w,b,-1,e.a),q=fn(e.b,w,b,e.ix,e.a);
   if(m!=='A'){
    assert.equal(p,models.C(e.a,w));assert.equal(q,models.C(e.b,w));
   }
   first+=p===e.first.best;second+=q===e.second.best;
   both+=p===e.first.best&&q===e.second.best;
  }
  const bytes=m==='B'?b.tokens.byteLength:'GI'.includes(m)?10*width:'HJ'.includes(m)?3*width:0;
  const row={seed,family,m,N:set.length,first,second,both,bytes};
  for(const [k,key] of ['first','second','total'].entries()){
   const t=times[j][k].sort((a,b)=>a-b);
   for(const p of [50,95])row[key+p]=t[Math.ceil(p*t.length/100)-1];
  }
  rows.push(row);
 }
}
for(let seed=13001;seed<=13032;seed++){
 const w=train(seed).replay;
 for(const [f,width] of [['breve',6],['estesa',16],['ampia',64]])batch(seed,w,f,width);
}
fs.writeFileSync(process.argv.includes('--replica')?'dati/12-replica.csv':'dati/12-verifica.csv',[Object.keys(rows[0]),...rows.map(Object.values)].join('\n')+'\n');
console.log(rows.length,check);
