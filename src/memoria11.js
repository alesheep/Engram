// Memoria lineare indirizzata. La riga i equivale al prodotto di un ingresso
// one-hot i per i pesi della memoria. Scrittura diretta con passo unitario.
function memoria11(W,n,audio,input){
 const N=input.length,count=Math.ceil(N/n),ids=new Uint8Array(count);
 const err=audio?new Int16Array(count*n):new Uint8Array(count*n);
 for(let i=0;i<count;i++){
  let best=Infinity,unit=0;
  for(let k=0;k<256;k++){
   let d=0;
   for(let j=0;j<n;j++){
    const dx=(input[i*n+j]||0)-W[k*n+j];
    d+=audio?dx*dx:+(dx!==0);
   }
   if(d<best){best=d;unit=k}
  }
  ids[i]=unit;
  for(let j=0;j<n;j++)err[i*n+j]=(input[i*n+j]||0)-W[unit*n+j];
 }
 // Nessun riferimento al segnale sorgente nella funzione di lettura.
 return lettura11(W,n,audio,N,ids,err);
}
function lettura11(W,n,audio,N,ids,err){
 const read=exact=>{
  const y=audio?new Int16Array(N):new Uint8Array(N);
  for(let i=0;i<N;i++)y[i]=W[ids[Math.floor(i/n)]*n+i%n]+(exact?err[i]:0);
  return y;
 };
 return {read,ids,bytes:ids.byteLength+err.byteLength};
}
if(typeof module!=='undefined')module.exports=memoria11;
