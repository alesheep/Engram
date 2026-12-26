const fs=require('node:fs'),assert=require('node:assert/strict'),memory=require('./memoria11');
for(const audio of [false,true])for(const n of audio?[4,8,16]:[2,4,8]){
 const type=audio?Int16Array:Uint8Array;
 const W=new type(Uint8Array.from(fs.readFileSync('dati/semi11/'+(audio?'a':'t')+n+'.bin')).buffer);
 const x=audio?new type([-32768,32767,0,-1,1,...Array.from({length:1024},(_,i)=>30000*Math.sin(i/41))]):new type(fs.readFileSync('docs/10.md'));
 const original=x.slice(),m=memory(W,n,audio,x);
 x.fill(0);
 assert.deepEqual(original,m.read(true));
 assert.notDeepEqual(original,m.read(false));
 console.log(audio,n,m.bytes);
}
