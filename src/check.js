const {train,truth,example,gradient,infer,rng}=require('./rete'),assert=require('node:assert/strict');
const w=train(41,0),e=example(rng(77),3),g=new Float64Array(57);
gradient(w,e,g);
const loss=()=>infer(w,e).y.reduce((s,v,i)=>s+.5*(v-truth(e.u,e.a).at(-1)[i])**2,0);
for(let i=0;i<57;i++){
 const old=w[i];w[i]=old+1e-5;const a=loss();w[i]=old-1e-5;
 assert.ok(Math.abs((a-loss())/2e-5-g[i])<1e-7);w[i]=old;
}
assert.deepEqual(truth([1,0],[[0,1,0],[1,0,.25]]).at(-1),[.25,1]);
assert.deepEqual(train(4001),train(4001));
console.log('Gradiente, trasformazioni e ripetibilità OK');
