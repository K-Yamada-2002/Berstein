import fs from 'node:fs';
const [file]=process.argv.slice(2);
const S=10n**30n,BINS=256;
const intq=s=>{const [n,d='1']=s.split('/').map(BigInt);return n*S/d;};
const J=[366n*S/1000n,733n*S/1000n];
const pad=[414213562373095048801688724209n,414213562373095048801688724210n];
const bound=(w,e=J)=>{
 let [a,b]=e;
 for(let i=w.length-1;i>=0;i--){
  const q=BigInt(w[i])*S+a,r=BigInt(w[i])*S+b;
  a=S*S/r;b=(S*S+q-1n)/q;
 }
 return [a,b];
};
const limits=(x,y,e)=>{
 const [a,b]=bound(x,e),[c,d]=bound(y,e);
 return [3n*S+a+c,3n*S+b+d];
};
for(const line of fs.readFileSync(file,'utf8').trim().split('\n')){
 const j=JSON.parse(line);
 if(!j.roots.length)continue;
 const L=intq(j.window[0]),U=intq(j.window[1]),data=[];
 if((U-L)%BigInt(BINS)!==0n)throw Error('bins not exact on grid');
 const W=(U-L)/BigInt(BINS);
 for(let bi=0;bi<BINS;bi++){
   const lo=L+BigInt(bi)*W,hi=lo+W;
   let visited=0,witness=null;
   const todo=j.roots.map((r,i)=>[...r.root.split('/'),i]);
   while(todo.length&&visited<16000){
     const [x,y,ri]=todo.pop();visited++;
     const [a,b]=limits(x,y,J);if(b<=lo||a>=hi)continue;
     const [c,d]=limits(x,y,pad);
     if(lo<c&&d<hi){witness=[bi,ri,x,y];break;}
     if(x.length===25&&y.length===25)continue;
     if(y.length===25||(x.length<25&&x.length<=y.length))todo.push([x+'2',y,ri],[x+'1',y,ri]);
     else todo.push([x,y+'2',ri],[x,y+'1',ri]);
   }
   if(witness)data.push(witness);
 }
 console.log(JSON.stringify({target:j.target,window:j.window,bins:BINS,found:data.length,witnesses:data}));
}
