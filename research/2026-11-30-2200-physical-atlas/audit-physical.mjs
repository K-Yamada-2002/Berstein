import fs from 'node:fs';
import assert from 'node:assert/strict';
const [data,meta,mask,proof,dep]=process.argv.slice(2);
const M=JSON.parse(fs.readFileSync(meta)),P=JSON.parse(fs.readFileSync(proof));
const rf=fs.readFileSync(mask), provided=fs.readFileSync(dep), built=Buffer.alloc(provided.length);
const tok=fs.readFileSync(data,'utf8').trim().split(/\s+/),D=2n**48n;
assert.equal(tok.shift(),'FREIMAN_DYADIC_GRAPH_V1');let pt=0;
const z=()=>BigInt(tok[pt++]), n=()=>Number(z()), d=()=>[z(),D], box=()=>[d(),d()];
const S=n(),E=n(),L=n(),H=n(),T=n(),NP=n(),root=n(),B=H-L+1;
assert(rf.length===S*S*B*T&&provided.length===rf.length);
const bands=Array.from({length:T},box);
const pairs=Array.from({length:NP},()=>[n(),n(),n()]);
const grid=Array.from({length:B+1},box);
const side=[];
for(let s=0;s<S;s++){
 box();const parity=n(),R=box(),anchor=n(),cnt=n(),tails=Array.from({length:cnt},box),moves=[];
 for(let a=0;a<E;a++){
  const result=n();
  if(result<0){moves.push(null);continue;}
  const spine=n();n();box();box();box();
  moves.push([result,spine,n(),n()]);
 }
 side.push({parity,R,anchor,tails,moves});
}
assert.equal(pt,tok.length);
const q=s=>{const[a,b]=s.split('/');return [BigInt(a),b?BigInt(b):1n];};
const add=([a,b],[c,d])=>[a*d+b*c,b*d],sub=([a,b],[c,d])=>[a*d-b*c,b*d],mul=([a,b],[c,d])=>[a*c,b*d],div=([a,b],[c,d])=>[a*d,b*c];
const cmp=([a,b],[c,d])=>a*d-b*c, le=(a,b)=>cmp(a,b)<=0n, sq=a=>mul(a,a);
const hull=arr=>arr.sort((a,b)=>le(a,b)?-1:1);
const f=(w,x)=>[...w].reduceRight(([a,b],c)=>[b,a+BigInt(c)*b],x);
const cd=w=>{let [,,c,d]=[...w].reduceRight(([a,b,c,d],u)=>[c,d,a+BigInt(u)*c,b+BigInt(u)*d],[1n,0n,0n,1n]);return [c,d];};
const kshape=(w,s)=>{const [c,d]=cd(w);return s.parity===w.length%2&&le(s.R[0],[c,d])&&le([c,d],s.R[1]);};
const leg=(b,w)=>b.every(z=>!w.includes(z));
const ix=(a,b)=>a*B*T+(b-L)*T;
const [start,stop,p,r,g]=P.root;const [U,V]=[Math.floor(g/S),g%S];
assert(kshape(p,side[U])&&kshape(r,side[V]));
const ambient=M.ambient??M.forbidden;assert(leg(ambient,p)&&leg(ambient,r));
function check(s,x,w){
 const st=side[s], mv=st.moves[x], cmd=M.ext[x],v=typeof cmd==='string'?cmd:cmd[0];
 const child=side[mv[0]], W=w+v;
 assert(kshape(W,child)&&leg(ambient,W));
 const lower=hull(child.tails[child.anchor].map(z=>f(W,z)));
 const upper=hull(child.tails[child.moves[0][3]].map(z=>f(W,z)));
 const [c,d]=cd(W);
 const R=child.tails[child.anchor].map(z=>sq(add([d,1n],mul([c,1n],z))));
 return [lower,upper,R];
}
const mix=(a,b,t)=>add(a,mul(t,sub(b,a)));
let cur=q(start);
for(const [a,b,x,y,child,l,h,i,j] of P.chain){
 const lo=q(a),hi=q(b), b0=side[U].moves[x],b1=side[V].moves[y];
 assert(pairs.some(([u,v,s])=>u===x&&v===y&&(!s||b0[1]&&b1[1])));
 assert.equal(child,b0[0]*S+b1[0]);assert(cmp(cur,lo)===0n&&cmp(lo,hi)<0n);
 for(let k=l;k<=h;k++)for(let t=i;t<j;t++){assert.equal(rf[ix(child,k)+t],1);built[ix(child,k)+t]=1;}
 const [al,ah,rl]=check(U,x,p),[bl,bh,rr]=check(V,y,r);
 const lambda=[div(rl[0],rr[1]),div(rl[1],rr[0])];
 assert(le(grid[l-L][1],lambda[0])&&le(lambda[1],grid[h+1-L][0]));
 const low=add([3n,1n],add(mix(al[1],ah[1],bands[i][0]),mix(bl[1],bh[1],bands[i][0])));
 const high=add([3n,1n],add(mix(al[0],ah[0],bands[j-1][1]),mix(bl[0],bh[0],bands[j-1][1])));
 assert(le(low,lo)&&le(hi,high));cur=hi;
}
assert.equal(cmp(cur,q(stop)),0n);assert(built.equals(provided));
console.log(JSON.stringify({steps:P.chain.length,roots:[p,r],scope:[start,stop],proved_exact_conditional_on_child_atoms:true,requires_closed_children:true}));
