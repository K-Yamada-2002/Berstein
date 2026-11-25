// Exact balanced transducer at q=4.1; not a covering of varying heights.
import { writeFileSync, readFileSync } from 'node:fs';
const W8=['131','2313','3132','323','23121','12132','22312','21322'];
const W9=W8.filter(w=>w!=='323').concat('21323','32312'), rules=process.argv[2]==='8'?W8:process.argv[2]==='none'?[]:process.argv[2]?.endsWith('.json')?JSON.parse(readFileSync(process.argv[2])):W9;
const root=process.argv[3]??'long';
const [A,B]=root==='empty'?['','']:root==='short'?['1212','2122']:root==='first'?['1211','2111']:['12123121231211','2123313312111'];
const J=[[2637n,10000n],[7914n,10000n]], abs=x=>x<0n?-x:x;
const gc=(a,b)=>b?gc(b,a%b):abs(a), norm=(m)=>{let d=m.reduce(gc,0n);if(m.find(x=>x!==0n)<0n)d=-d;return m.map(x=>x/d);};
const cmp=([a,b],[c,d])=>a*d-b*c;
const rat=(a,b)=>b<0n?[-a,-b]:[a,b];
const mat=(a,b,c,d)=>[BigInt(a),BigInt(b),BigInt(c),BigInt(d)];
const mult=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const H=d=>mat(0,1,1,d);
const inv=([a,b,c,d])=>[d,-b,-c,a];
const M=w=>[...w].reduce((m,d)=>mult(m,H(d)),mat(1,0,0,1));
const V=([a,b,c,d],[x,y])=>rat(a*x+b*y,c*x+d*y);
const mn=(a,b)=>cmp(a,b)<0?a:b, mx=(a,b)=>cmp(a,b)>0?a:b;
const legal=w=>!rules.some(f=>w.includes(f));
const states=[...new Set(['',...rules.flatMap(w=>[...w].map((_,i)=>w.slice(0,i)))])].sort((a,b)=>b.length-a.length);
const id=w=>states.findIndex(x=>w.endsWith(x));
const tr=states.map(s=>[...'123'].flatMap(d=>legal(s+d)?[[d,id(s+d)]]:[]));
// Drop dead automaton states before using greedy extremal continuations.
let prev=null,live=tr.map(()=>true);
while(!prev||live.some((x,i)=>x!==prev[i])){
 prev=live;
 live=tr.map(row=>row.some(([_,j])=>prev[j]));
}
for(let i=0;i<tr.length;i++)tr[i]=tr[i].filter(([_,j])=>live[j]);
const tail=[...states].map((_,i)=>!live[i]?null:[true,false].map(lo=>{
 let s=i,w='';
 for(let j=0;j<48;j++){const t=lo===(j%2===0)?tr[s].at(-1):tr[s][0];if(!t)throw Error('dead');w+=t[0];s=t[1];}
 const u=J.map(x=>V(M(w),x));
 return lo?mn(...u):mx(...u);
}));
function stepBox(m,L,R){
 const [a,b,c,d]=m;
 const [p,q]=R[0],[r,s]=R[1],out=[];
 for(const sgn of [1n,-1n]){
  let l=L[0],h=L[1];
  // Denominator sign, then both image inequalities as affine forms.
  for (const [u0,v0] of [[c,d],[q*a-p*c,q*b-p*d],[r*c-s*a,r*d-s*b]]){
   const u=u0*sgn,v=v0*sgn;
   if(u===0n){if(v<0n){l=null;break;}continue;}
   const x=rat(-v,u);
   if(u>0n)l=mx(l,x);else h=mn(h,x);
   if(cmp(l,h)>0n){l=null;break;}
  }
  if(l)out.push([l,h]);
 }
 return out;
}
const T=mat(-10,11,0,10), m=norm(mult(mult(inv(M(B)),T),M(A)));
let nodes=[], ix=new Map(), out=[];let cuts=0,maxSeen=0;
function add(l,r,g){
 const key=[l,r,...g.map(String)].join(':');
 if(ix.has(key))return ix.get(key);
 if(!tail[l]||!tail[r]){cuts++;return -1;}
 const ranges=stepBox(g,tail[l],tail[r]);if(!ranges.length){cuts++;return -1;}
 if(ranges.length>1)throw Error('two ranges: choose policy explicitly');
 const [u,v]=ranges[0], [a,b,c,d]=g;
 const x=[u[0]*v[1]+v[0]*u[1],2n*u[1]*v[1]];
 const den=c*x[0]+d*x[1], det=abs(a*d-c*b);
 // |d y / d x| = |det G| / (c x + d)^2.
 const splitLeft=det*x[1]**2n>=den**2n;
 const arr=nodes.length;ix.set(key,arr);nodes.push({l,r,g,splitLeft,edges:[]});
 maxSeen=Math.max(maxSeen,...g.map(v=>Number(abs(v))));
 return arr;
}
add(id(A),id(B),m);
const limit=Number(process.argv[4]??300000);
for(let j=0;j<nodes.length&&nodes.length<=limit;j++){
 const {l,r,g,splitLeft,edges}=nodes[j];
 if(splitLeft)for(const [z,v] of tr[l]){
   const s=add(v,r,norm(mult(g,H(z))));
   if(s>=0)edges.push([s,z,1]);
 }
 else for(const [z,v] of tr[r]){
   const s=add(l,v,norm(mult(inv(H(z)),g)));
   if(s>=0)edges.push([s,z,0]);
 }
}
const closed=nodes.length<=limit;
console.log(JSON.stringify({alphabet:rules,root:[A,B],N:nodes.length,cuts,maxSeen,closed,edges:nodes.reduce((a,x)=>a+x.edges.length,0)}));
if(closed){
 // Sink peeling leaves exactly vertices with some infinite path, in a finite graph.
 const n=nodes.length, indeg=nodes.map(x=>x.edges.length), parents=nodes.map(x=>[]), todo=[];
 for(let i=0;i<n;i++)for(const [j] of nodes[i].edges)parents[j].push(i);
 for(let i=0;i<n;i++)if(indeg[i]===0)todo.push(i);
 for(let i=0;i<todo.length;i++)for(const p of parents[todo[i]])if(--indeg[p]===0)todo.push(p);
 const live=indeg.reduce((a,x)=>a+(x>0),0);
 console.log(JSON.stringify({trimmed:todo.length,live,rootLive:indeg[0]>0}));
 if(process.argv[5]){
  writeFileSync(process.argv[5],JSON.stringify(nodes.map((x,i)=>({...x,g:x.g.map(String),live:indeg[i]>0}))));
 }
}
