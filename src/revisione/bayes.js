const {pretrain,predict,episode}=require('../prova10'),E=require('../rete');
const data=[];
for(let seed=5001;seed<=5064;seed++){
 const model=pretrain(seed),episodes=world(seed,model,'ABA').flat();
 let p=1,h=1/176,err=.05,correct=0;
 for(const {f,coin,target} of episodes){
  const [a,b]=model.heads.map(x=>predict(x,f)),y=target^+(coin<err);
  correct+=((p>=.5?a:b)===target);
  const x=p*(a===y?1-err:err),z=(1-p)*(b===y?1-err:err);
  p=h+(1-2*h)*(x/(x+z));
 }
 data.push(correct/episodes.length)
}
require("node:fs").writeFileSync("dati/revisione10.json",JSON.stringify(data));console.log("bayes",100*data.reduce((a,b)=>a+b)/64);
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
