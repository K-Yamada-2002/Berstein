// Exhaustive fixed-depth audit; no greedy approximation or directed-search witness.
import assert from 'node:assert/strict';
const B=['131','132','231'];
const roots=['121','211'];
const tLo=[409999n,100000n],tHi=[4100001n,1000000n];
const cmp=([a,b],[c,d])=>a*d-b*c;
const shift=(s,t)=>{
 for(let j=s.length-1;j>=0;j--)t=[t[1],BigInt(s[j])*t[1]+t[0]];
 return t;
};
const sum=([a,b],[c,d])=>[a*d+b*c+3n*b*d,b*d];
function full(root,k){
 let w=[root];
 while(w[0].length<k)w=w.flatMap(s=>['1','2','3'].map(d=>s+d).filter(q=>B.every(b=>!q.endsWith(b))));
 return w.map(s=>{const a=shift(s,[0n,1n]),b=shift(s,[1n,1n]);return cmp(a,b)<0?[a,b]:[b,a];});
}
for(let k=4;k<=10;k++){
 const [A,C]=roots.map(s=>full(s,k));let lower=0,upper=0,open=0;
 let low=null,high=null;
 for(const [a,b] of A)for(const [c,d] of C){
  const l=sum(a,c),u=sum(b,d);
  if(cmp(u,tLo)<=0n){lower++;if(!low||cmp(low,u)<0n)low=u;}
  else if(cmp(l,tHi)>=0n){upper++;if(!high||cmp(l,high)<0n)high=l;}
  else open++;
 }
 assert.equal(lower+upper+open,A.length*C.length);
 if(open===0){
  assert(lower&&upper&&cmp(low,tLo)<=0n&&cmp(tHi,high)<=0n);
  console.log(JSON.stringify({passed:true,bans:B,root:roots,k,counts:[A.length,C.length],pairs:A.length*C.length,lower,upper,
   certified_gap:[low.map(String),high.map(String)],inward:[tLo.map(String),tHi.map(String)]}));
  process.exit(0);
 }
}
throw Error('No exclusion found within tested cylinder depths.');
