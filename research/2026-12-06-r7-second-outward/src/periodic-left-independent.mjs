import fs from 'node:fs';
import assert from 'node:assert/strict';
const [p,s]=process.argv.slice(2);
const C=JSON.parse(fs.readFileSync(p,'utf8')), G=JSON.parse(fs.readFileSync(s,'utf8'));
const W=G.bans,R=W.map(rev),r=24;
function rev(w){return [...w].reverse().join('')}
const legal=(w,bs)=>bs.every(v=>!w.includes(v));
const add=([a,b],[c,d])=>[a*d+b*c,b*d],lt=([a,b],[c,d])=>a*d<b*c;
const mul=([a,b],[c,d])=>[a*c,b*d], neg=([a,b])=>[-a,b];
const rat=s=>{let x=String(s).split('/').map(BigInt);return [x[0],x[1]??1n]};
const threshold=rat(G.threshold),three=[3n,1n];
const mat=w=>{let a=1n,b=0n,c=0n,d=1n;for(const v of w){const z=BigInt(v);[a,b,c,d]=[b,a+b*z,d,c+d*z]}return [a,b,c,d]};
const cf=([a,b,c,d],[p,q])=>[a*p+b*q,c*p+d*q];
const box=w=>{const m=mat(w),l=cf(m,[1n,4n]),h=cf(m,[4n,5n]);return lt(l,h)?[l,h]:[h,l]};
let nodes=0;const todo=[['','']],exceptions=[];
while(todo.length>0) {
 const [a,b]=todo.pop(); nodes++;
 if(!legal(rev(a)+'3'+b,W))continue;
 if(!lt(threshold,add(add(box(a)[1],box(b)[1]),three)))continue;
 if(a.length===r&&b.length===r)exceptions.push([a,b]);
 else if(a.length<=b.length)for(const d of '123')todo.push([a+d,b]);
 else for(const d of '123')todo.push([a,b+d]);
}
assert.deepEqual(exceptions.map(([a,b])=>rev(a)+'3'+b).sort(),[...C.exceptions].sort());
function extremal(prefix,B){
 const partial=[...new Set(['',...B.flatMap(w=>[...w].map((_,i)=>w.slice(0,i)))])].sort((u,v)=>v.length-u.length);
 const context=w=>partial.find(x=>w.endsWith(x));
 let w=prefix,s=context('3'+w); const visited=new Map();
 while(!visited.has(s+':'+w.length%2)){
  visited.set(s+':'+w.length%2,w.length);
  const d=[...(w.length%2?'321':'123')].find(d=>legal(s+d,B));
  assert(d);w+=d;s=context(s+d);
 }
 const k=visited.get(s+':'+w.length%2);
 return [w.slice(0,k),w.slice(k)];
}
function sqrt(n){if(n<2n)return n;let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let b=(a+n/a)>>1n;if(b>=a)return a;a=b;}}
const scale=10n**130n;
function quadratic(w){
 const [a,b,c,d]=mat(w);assert(c>0n);
 const x=a-d,k=sqrt((x*x+4n*b*c)*scale**2n);
 return [[x*scale+k,2n*c*scale],[x*scale+k+1n,2n*c*scale]];
}
function exactArm([pre,period]){
 let z=quadratic(period).map(x=>cf(mat(pre),x));
 if(lt(z[1],z[0]))z.reverse();return z;
}
const candidates=exceptions.map(([a,b])=>{
 const L=extremal(a,R), H=extremal(b,W);
 const u=exactArm(L),v=exactArm(H); return {L,H,t:[add(add(three,u[0]),v[0]),add(add(three,u[1]),v[1])]};
}).sort((a,b)=>lt(a.t[0],b.t[0])?-1:1);
const z=candidates.at(-1);assert(candidates.length===1);
assert(lt(threshold,z.t[0]));
assert.deepEqual(z.L,C.left);assert.deepEqual(z.H,C.right);
const sc=d=>{const n=sqrt(d*scale**2n);return [[n,scale],[n+1n,scale]]};
const g=i=>add(add(rat('64728629392541447267/29600418085663838287'),neg(mul(sc(10n)[1-i],rat('2/21465132766978853')))),mul(sc(252590n)[i],rat('6/1379')));
assert(lt(g(0),z.t[1])&&lt(z.t[0],g(1)));
const fmt=([a,b],d=45)=>{const j=(a*10n**BigInt(d)/b).toString().padStart(d+1,'0');return j.slice(0,-d)+'.'+j.slice(-d)};
const window=(w,j)=>{let q='';for(let h=-r;h<=r;h++)q+=w[(j+h+w.length*40)%w.length];return q};
for(const w of [rev(C.left[1]),C.right[1]])for(let i=0;i<w.length;i++)assert(!C.exceptions.includes(window(w,i)));
const rows=[];
for(const {period:w,mark,length, repeats, height} of C.samples){
 assert(w.length===length&&legal(w+w.slice(0,Math.max(...W.map(w=>w.length))-1),W));
 const hits=Array.from({length:w.length},(_,i)=>i).filter(i=>C.exceptions.includes(window(w,i)));
 assert.deepEqual(hits,[mark]);
 const rot=(q,i)=>q.slice(i)+q.slice(0,i);
 const u=quadratic(rot(w,(mark+1)%w.length)),v=quadratic(rot(rev(w),w.length-mark));
 const lo=add(add(three,u[0]),v[0]),hi=add(add(three,u[1]),v[1]);
 assert(lt(threshold,lo)&&lt(hi,g(0)));
 assert(lt(rat(height[0]),hi)&&lt(lo,rat(height[1])));
 const dl=add(g(0),neg(hi)),dh=add(g(1),neg(lo));
 rows.push({repeats,length,height:fmt(lo,90),delta:[fmt(dl,112),fmt(dh,112)]});
}
console.log(JSON.stringify({verified:true,independent_bulk_nodes:nodes,all_samples:rows},null,2));
