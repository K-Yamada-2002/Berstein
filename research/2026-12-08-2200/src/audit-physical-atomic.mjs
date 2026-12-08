import fs from "node:fs";
import assert from "node:assert/strict";
const [data,meta,mask,chain]=process.argv.slice(2),S=JSON.parse(fs.readFileSync(meta)),B=JSON.parse(fs.readFileSync(chain)),rows=B.chain;
const A=fs.readFileSync(mask),Z=fs.readFileSync(data,"utf8").trim().split(/\s+/),D=2n**48n;
assert(Z.shift()==="FREIMAN_DYADIC_GRAPH_V1");
let pos=0;
const b=()=>BigInt(Z[pos++]), i=()=>Number(b()), qt=()=>[b(),D], box=()=>[qt(),qt()];
const n=i(),e=i(),L=i(),H=i(),t=i(),P=i();i();
assert(t>=2&&t<=64&&A.length===n*n*(H-L+1)*t);
const bands=Array.from({length:t},box);pos+=3*P;
const grid=Array.from({length:H-L+2},box),geometry=[];
for(let s=0;s<n;s++){
 box();const parity=i(),r=box(),anc=i(),rlen=i(),tails=Array.from({length:rlen},box);
 assert(i()===s);i();i();box();box();box();
 const a=i(),z=i();assert(a===anc);geometry.push({parity,r,x:tails[a],y:tails[z]});
 for(let k=1;k<e;k++){if(i()<0)continue;pos+=10;}
}
assert(pos===Z.length);
const q=(s)=>{const [a,b]=s.split("/");return [BigInt(a),b?BigInt(b):1n];};
const add=([a,b],[c,d])=>[a*d+b*c,b*d];
const sub=([a,b],[c,d])=>[a*d-b*c,b*d];
const mul=([a,b],[c,d])=>[a*c,b*d];
const div=([a,b],[c,d])=>[a*d,b*c];
const sq=x=>mul(x,x),cmp=([a,b],[c,d])=>a*d-b*c;
const inside=(p,[l,r])=>cmp(p,l)>=0n&&cmp(p,r)<=0n;
const rev=w=>[...w].reverse().join('');
const order=(x,y)=>cmp(x,y)<0n?-1:cmp(x,y)>0n?1:0;
const evalCF=(w,x)=>[...w].reduceRight(([a,b],d)=>[b,a+BigInt(d)*b],x);
const cfmat=w=>[...w].reduceRight(([a,b,c,d],x)=>[c,d,a+BigInt(x)*c,b+BigInt(x)*d],[1n,0n,0n,1n]);
const suffixes=[...new Set(S.forbidden.flatMap(x=>Array.from({length:x.length},(_,i)=>x.slice(0,i))))].sort((a,b)=>b.length-a.length);
const extra=S.additional_bans??[];
const X=[...new Set(extra.flatMap(w=>Array.from({length:w.length},(_,i)=>w.slice(0,i))))].sort((a,b)=>b.length-a.length);
const key=w=>[suffixes.find(k=>w.endsWith(k)),w.length%2,w.slice(-2)];
for(let j=0;j<t;j++) {
 assert(cmp(bands[j][0],[BigInt(j),BigInt(t)])===0n);
 assert(cmp(bands[j][1],[BigInt(j+1),BigInt(t)])===0n);
}
const mix=(a,b,t)=>add(mul(a,sub([1n,1n],t)),mul(b,t));
const legal=w=>!S.forbidden.some(x=>w.includes(x));
function side(w,index){
 const v=geometry[index];assert(JSON.stringify(key(w))===JSON.stringify(S.geometry[index]));
 // These marked-root branch prefixes themselves are legal in this language.
 assert(legal(w)&&extra.every(x=>!w.includes(x)));
 if(S.filter_mode==="split")assert(S.copied_base_states[index][1]===X.find(x=>w.endsWith(x)));
 const [,,c,d]=cfmat(w);assert(inside([c,d],v.r));
 const Z=(X)=>X.map(x=>evalCF(w,x)).sort(order);
 const Q=v.x.map(x=>sq(add([d,1n],mul([c,1n],x)))).sort(order);
 return [Z(v.x),Z(v.y),Q];
}
const [floor,ceiling,rootSpec]=process.argv.slice(6);
const pairs=rootSpec.split(",").map(x=>x.split("/"));
let previous=q(B.upper);
assert(cmp(previous,q(ceiling))===0n);
const lo=q(B.guard_floor); assert(cmp(lo,q(floor))===0n);
for(const [x,y,a,b,g,k,w,index,end=w] of rows){
 assert([[a,b],[b,a]].some(([a,b])=>pairs.some(([u,v])=>a.startsWith(u)&&b.startsWith(v))));
 assert(index===(g*(H-L+1)+k-L)*t+w && 0<=w&&w<=end&&end<t);
 for(let j=w;j<=end;j++){
  assert(A[index+j-w]===1);
  if(j>w)assert(cmp(bands[j-1][1],bands[j][0])===0n);
 }
 const [al,ar,p]=side(a,Math.floor(g/n)),[bl,br,z]=side(b,g%n);
 const R=a===b?[[1n,1n],[1n,1n]]:[div(p[0],z[1]),div(p[1],z[0])];
 if(a===b)assert(Math.floor(g/n)===g%n);
 assert(cmp(R[0],grid[k-L][1])>=0n&&cmp(R[1],grid[k-L+1][0])<=0n,JSON.stringify({a,b,g,k}));
 const u=al.map((x,i)=>add([3n,1n],add(x,bl[i]))),v=ar.map((x,i)=>add([3n,1n],add(x,br[i])));
 const lower=mix(u[1],v[1],bands[w][0]),upper=mix(u[0],v[0],bands[end][1]);
 assert(cmp(lower,q(x))<=0n&&cmp(q(y),upper)<=0n&&cmp(q(x),previous)<0n&&cmp(previous,q(y))<=0n);
 assert(cmp(q(x),lo)>=0n);
 previous=q(x);
}
assert(rows.length>0&&cmp(previous,lo)===0n);
console.log(JSON.stringify({root_rows:rows.length,interval:[B.guard_floor,B.upper],exact:true,
 admissible_mask_bytes:A.length,claimed_graft_join_exact:true}));
