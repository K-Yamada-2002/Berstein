// Different replay: at each center expand the larger raw cylinder shape;
// reject by an explicit claimed cap, not by greedy maxima or a learned score.
import assert from "node:assert/strict";
const [rule,p,q,n,C]=process.argv.slice(2),ban=rule.split(','),R=Number(n);
const [T,D]=C.split('/').map(BigInt);
assert(R>=Math.max(...ban.map(x=>x.length)));
assert(ban.every(w=>ban.includes(w.split('').reverse().join(''))));
const bad=w=>ban.some(p=>w.includes(p));
const rev=p=>p.split('').reverse().join('');
const S=['1','2','3'];
const cf=(p,f)=>[...p].reduceRight(([n,d],i)=>[d,n+BigInt(i)*d],f);
const ord=([a,b],[c,d])=>a*d-c*b;
const I=[[1n,4n],[4n,5n]];
for(const d of S)for(const f of I){
 const u=cf(d,f);assert(ord(u,I[0])>=0n&&ord(u,I[1])<=0n);
}
const cache=new Map(),hi=w=>{
 let r=cache.get(w);
 if(!r){const f=I.map(z=>cf(w,z));r=ord(f[0],f[1])>0n?f[0]:f[1];cache.set(w,r);}
 return r;
};
const safe=(p,q)=>{
 const [a,b]=hi(p),[c,d]=hi(q);
 return D*(3n*b*d+a*d+b*c)<=T*b*d;
};
const U=I[1]; // universal one-arm enclosure, no 313 assumption
const nearSafe=z=>{
 const [a,b]=hi(z),[c,d]=U;
 return D*(3n*b*d+a*d+b*c)<=T*b*d;
};
let nodes=0,tested=0;
function global(p,q){
 nodes++;
 if(safe(p,q))return;
 if(p.length===R&&q.length===R)throw Error('unsafe background '+p+' '+q);
 const left=p.length<=q.length;
 for(const i of S){
  const u=left?p+i:p,v=left?q:q+i;
  if(!bad(rev(u)+'3'+v))global(u,v);
 }
}
global('','');
console.log({rule,rawRadius:R,rationalBound:C,nodes});
