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
// One-arm bound only uses the base 313 ban. Greedy order for CF alternates.
let branch='3';
for(let i=0;i<20;i++){
 const order=i%2?['3','2','1']:['1','2','3'];
 const digit=order.find(d=>!(branch+d).endsWith('313'));
 assert(digit);branch+=digit;
}
const U=hi(branch.slice(1));
assert(U[0]*1000000n<=736068n*U[1]);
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
function armLegal(core,w){
 const z=core.slice(-(Math.max(...ban.map(w=>w.length))-1));
 return !bad(z+w);
}
const capCore=(l,r,armL,armR)=>{
 const visit=(u,v)=>{
  nodes++;
  if(safe(l+u,r+v))return;
  if(u.length===R&&v.length===R)throw Error('unsafe rooted '+[l,r,u,v]);
  if(l.length+u.length<=r.length+v.length&&u.length<R||v.length===R){
   for(const d of S)if(armLegal(armL,u+d))visit(u+d,v);
  }else for(const d of S)if(armLegal(armR,v+d))visit(u,v+d);
 };
 tested++;visit('','');
};
const W=rev(p)+'3'+q;
for(let i=0;i<W.length;i++)if(W[i]==='3'&&i!==p.length) capCore(rev(W.slice(0,i)),W.slice(i+1),p,q);
for(const [l,r] of [[p,q],[q,p]]){
 const X=rev(l)+'3'+r;
 function near(z,a=''){
  nodes++;
  if(nearSafe(z))return;
  if(armLegal(l,rev(z)+'3')) capCore(z+X,'',r,l+rev(z)+'3');
  if(z.length+1<R)for(const d of S)if(!bad('3'+z+d))near(z+d);
 }
 near('');
}
console.log({rule,root:[p,q],rawRadius:R,rationalBound:C,nodes,tested});

