/* Independent exact reconstruction of the one exceptional upper bound. */
import fs from 'node:fs';import assert from 'node:assert/strict';
const [pr,co]=process.argv.slice(2),P=JSON.parse(fs.readFileSync(pr,'utf8')),E=JSON.parse(fs.readFileSync(co,'utf8'));
const B=P.bans,rev=w=>[...w].reverse().join(''),R=B.map(rev);
const legal=(w,bs)=>bs.every(v=>!w.includes(v));
assert(P.radius===24&&P.near.every(x=>!x.exceptional.length)&&P.bulk.exceptional.length===1);
const [l,r]=P.bulk.exceptional[0];assert(legal(rev(l)+'3'+r,B));
function dst(w,b){
 const all=[...new Set(['',...b.flatMap(v=>[...v].map((_,n)=>v.slice(0,n)))])].sort((a,b)=>b.length-a.length);
 const ctx=w=>all.find(x=>w.endsWith(x));const seen=new Map();let state=ctx('3'+w);
 for(;;){
  const k=state+'-'+w.length%2;
  if(seen.has(k)){const n=seen.get(k);return [w.slice(0,n),w.slice(n)];}
  seen.set(k,w.length);
  const x=[...(w.length%2?'321':'123')].find(x=>legal(state+x,b));
  assert(x);w+=x;state=ctx(state+x);
 }
}
const L=dst(l,R),H=dst(r,B);assert.deepEqual(L,E.left);assert.deepEqual(H,E.right);
assert([L,H].every(([p,c])=>['33','23121','22'].every(f=>!(p+c.repeat(f.length+1)).includes(f))));
const plus=([a,b],[c,d])=>[a*d+b*c,b*d], neg=([a,b])=>[-a,b], sub=(a,b)=>plus(a,neg(b));
const mul=([a,b],[c,d])=>[a*c,b*d], div=([a,b],[c,d])=>[a*d,b*c];
const same=([a,b],[c,d])=>a*d===b*c;
const Q=x=>[BigInt(x),1n],f=s=>s.split('/').map(BigInt);
const CF=w=>{let a=1n,b=0n,c=0n,d=1n;for(const x of [...w].reverse()){const z=BigInt(x);[a,b,c,d]=[c,d,a+z*c,b+z*d];}return [a,b,c,d];};
function sqrt(x){let a=x,b=(a+1n)/2n;while(b<a){a=b;b=(a+x/a)/2n;}return a;}
function radical([pre,period],base){
 const [a,b,c,d]=CF(period),D=BigInt(base),disc=(a-d)**2n+4n*b*c;
 assert(disc%D===0n);
 const k=sqrt(disc/D);assert(k*k*D===disc);
 const x=[a-d,2n*c],y=[k,2n*c],[A,B,C,F]=CF(pre);
 const p=plus(mul(Q(A),x),Q(B)),q=mul(Q(A),y),r=plus(mul(Q(C),x),Q(F)),s=mul(Q(C),y);
 const norm=sub(mul(r,r),mul(Q(D),mul(s,s)));
 return [div(sub(mul(p,r),mul(Q(D),mul(q,s))),norm),div(sub(mul(q,r),mul(p,s)),norm)];
}
assert.deepEqual(E.radicals.map(([,d])=>d),[10,252590]);
const a=radical(L,10),b=radical(H,252590);
assert(same(plus(Q(3),plus(a[0],b[0])),f(E.rational)));
assert(same(a[1],f(E.radicals[0][0]))&&same(b[1],f(E.radicals[1][0])));
console.log(JSON.stringify({same_rational:true,same_radicals:true,guard_contexts:'greedy suffix/parity',markers_absent:['33','23121','22']}));
