'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),os=require('node:os'),path=require('node:path');
const {rng}=require('./rete'),{R,S,T,history,serialize,restore,choose,env,options,run}=require('./esperienza13');
const extra=process.argv.includes('--ripasso');
const startSeed=extra?16001:15001;
if(extra)for(const mode of ['filtro','ripeti','ripasso'])options[mode]={audit:true,adapt:true,memory:true};
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'engram13-')),file=path.join(tmp,'memory.json');
function disk(s){fs.writeFileSync(file,s);return fs.readFileSync(file,'utf8')}
function csv(name,a){fs.writeFileSync('dati/13-'+name+'.csv',[Object.keys(a[0]),...a.map(Object.values)].join('\n')+'\n')}
const rows=[],links=[],traces=[],clock=process.hrtime.bigint;
const reference=(e,change)=>e.frames.map((x,t)=>{
 const read=e.inspect[+(change&&t>T/2)];
 const costs=new Uint16Array(R),z=new Float64Array(R),truth=new Float64Array(R);
 for(let j=0;j<R;j++){read(x,j,costs,truth,'vero');read(x,j,costs,z,'real')}
 return {costs,z,truth,ideal:choose(costs,truth,'vero'),full:choose(costs,z,'real')};
});
function quality(b,actual){
 let tp=0,fp=0,fn=0;
 b.w.forEach((x,i)=>{if(x>=.5){if(actual[i])tp++;else fp++}else if(actual[i])fn++});
 return {tp,fp,fn};
}
function evaluate(seed,e,h,change,mode,ref,times){
 const stats=Array.from({length:4},(_,q)=>({seed,scenario:change?'cambio':'stabile',mode,q:q+1,n:256,
  queries:0,different:0,wrong:0,blocked:0,stops:0,old:0,oldSteps:0,missed:0,needed:0}));
 const seq=[];
 const observe=(t,y,count,costs,z,flag,b,format,updates,rejected)=>{
  const o=ref[t],s=stats[Math.floor((t-1)/256)],p=ref[t-1];
  seq.push(y);
  s.queries+=count;s.different+=y!==o.full;s.wrong+=y!==o.ideal;
  s.blocked+=y>=0&&(o.truth[y]>0||o.costs[y]>72);s.stops+=y===-1;
  let stale=0;
  for(let j=0;j<R;j++){
   const actual=o.costs[j]!==p.costs[j]||(o.z[j]>0)!==(p.z[j]>0);
   s.needed+=actual;s.missed+=actual&&!flag[j];
   stale+=costs[j]!==o.costs[j]||(z[j]>(format==='q8'?127:0))!==(o.z[j]>0);
  }
  s.old+=stale;s.oldSteps+=stale>0;
  if(!(t%256)){
   Object.assign(s,quality(b,e.indices[+(change&&t>T/2)]));
   if(extra)Object.assign(s,{updates,rejected});
  }
  if(seed===startSeed&&change&&(extra?['esperto','revisione','verifica','ripasso']:['esperto','revisione','verifica','mescolato']).includes(mode))
   traces.push([mode,t,count,stale,y,o.full,o.ideal,flag.reduce((v,k,j)=>v+k*2**j,0)]);
 };
 const out=run(e,h,change,mode,observe);
 if(mode==='revisione'||mode==='ripasso'){
  const again=[];
  const restored=run(e,h,change,mode,(t,y)=>again.push(y),disk);
  assert.deepEqual(restored,out);assert.deepEqual(again,seq);
 }
 if(['indice','completo','otto','uno'].includes(mode)){
  if(mode==='indice'||mode==='completo')assert.equal(stats.reduce((v,s)=>v+s.different,0),0);
 }
 const ts=times.slice().sort((a,b)=>a-b);
 stats.forEach(s=>{s.medianUs=ts[4]/1000;s.p95Us=ts.at(-1)/1000});
 rows.push(...stats);
 return seq;
}
try{
 for(let seed=startSeed;seed<startSeed+32;seed++){
  const e=env(seed),h=history(seed,e.paths[0]);
  for(const k in h){
   const before=h[k];h[k]=restore(disk(serialize(before)));assert.deepEqual(before,h[k]);
   links.push({seed,h:k,...quality(h[k],e.indices[0]),unseen:h[k].seen.filter(x=>x===0).length});
  }
  if(seed===15001)fs.writeFileSync('dati/13-memoria.json',serialize(h[1024])+'\n');
  for(const change of [false,true]){
   const ref=reference(e,change),modes=extra?['completo','esperto','verifica','revisione','filtro','ripeti','ripasso']:Object.keys(options),times=Object.fromEntries(modes.map(m=>[m,[]])),r=rng(seed*595+111);
   for(let rep=0;rep<12;rep++){
    const start=Math.floor(r()*modes.length),dir=r()<.5?-1:1;
    for(let i=0;i<modes.length;i++){
     const mode=modes[(start+i*dir+modes.length)%modes.length];
     const t0=clock(),out=run(e,h,change,mode),dt=Number(clock()-t0);
     if(rep>=3)times[mode].push(dt);
     assert.ok(out.steps>=R);
    }
   }
   const seq={};
   for(const m of modes)seq[m]=evaluate(seed,e,h,change,m,ref,times[m]);
   if(!extra)assert.deepEqual(seq.uno,seq.esperto);
  }
 }
 csv(extra?'ripasso':'decisioni',rows);if(!extra)csv('legami',links);
 fs.writeFileSync(extra?'dati/13-traccia-ripasso.csv':'dati/13-traccia.csv','mode,t,queries,stale,choice,full,ideal,mask\n'+traces.join('\n')+'\n');
 console.log(rows.length,os.cpus()[0].model,process.version);
}finally{fs.rmSync(tmp,{recursive:true})}
