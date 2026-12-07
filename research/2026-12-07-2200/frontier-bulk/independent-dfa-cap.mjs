/* Directed audit using fixed-length min/max dynamic programming, not the
   Python eventual-cycle and reverse-greedy computations. */
import fs from 'node:fs';
import assert from 'node:assert/strict';
const alphabet=['1','2','3'];
const D=10n**60n,DS=D*D;
const lower=(d,x)=>DS/(BigInt(d)*D+x);
const upper=(d,x)=>{const q=BigInt(d)*D+x;return (DS+q-1n)/q;};
const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
const parse=(x)=>{const [s,t='']=x.split('.');return [BigInt(s+t),10n**BigInt(t.length)]};
const le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
function audit(B,steps){
 const prefixes=[...new Set(B.flatMap(w=>Array.from({length:w.length},(_,k)=>w.slice(0,k))))]
   .filter(p=>!B.some(w=>p.includes(w))).sort((a,b)=>b.length-a.length||a.localeCompare(b));
 const I=new Map(prefixes.map((v,i)=>[v,i]));
 let E=[];
 for (const [i,p] of prefixes.entries())for(const d of alphabet){
  const w=p+d;
  if(!B.some(q=>w.endsWith(q))){
   const s=prefixes.find(k=>w.endsWith(k));
   assert(typeof s==='string');
   E.push([i,d,I.get(s)]);
  }
 }
 let active;
 for(;;){
  const initial=new Set(E.map(x=>x[0])),final=new Set(E.map(x=>x[2]));
  active=new Set([...initial].filter(i=>final.has(i)));
  const F=E.filter(e=>active.has(e[0])&&active.has(e[2]));
  if(F.length===E.length)break;E=F;
 }
 const n=prefixes.length,P=Array.from({length:n},()=>[]),Q=Array.from({length:n},()=>[]);
 for(const [a,d,b] of E){Q[a].push([d,b]);P[b].push([d,a]);}
 // Keep lower/upper enclosing the true infimum and supremum separately.
 // A cylinder's upper endpoint is decreasing in its terminal value.
 function propagate(edges){
  let lo=Array.from({length:n},()=>[D/4n,4n*D/5n]), hi=lo.map(p=>p.slice());
  for(let j=0;j<steps;j++){
   const lo1=[],hi1=[];
   for(const arcs of edges){
    if(!arcs.length){lo1.push([D/4n,4n*D/5n]);hi1.push([D/4n,4n*D/5n]);continue;}
    let m0=D,m1=D,v0=0n,v1=0n;
    for(const [d,s] of arcs){
     m0=min(m0,lower(d,hi[s][1]));m1=min(m1,upper(d,hi[s][0]));
     v0=max(v0,lower(d,lo[s][1]));v1=max(v1,upper(d,lo[s][0]));
    }
    lo1.push([m0,m1]);hi1.push([v0,v1]);
   }
   lo=lo1;hi=hi1;
  }
  return hi;
 }

 const root=active.values().next().value;
 const reachable=arcs=>{
  const seen=new Set([root]),todo=[root];
  for(let k=0;k<todo.length;k++)for(const [,j] of arcs[todo[k]])if(!seen.has(j)){todo.push(j);seen.add(j);}
  return seen.size;
 };
 const strongly_connected=reachable(P)===active.size&&reachable(Q)===active.size;
 const before=propagate(P),after=propagate(Q);
 let lo=0n,hi=0n,center=0;
 for(const [s,d,t] of E){
  if(d!=='3')continue;
  lo=max(lo,3n*D+before[s][0]+after[t][0]);
  hi=max(hi,3n*D+before[s][1]+after[t][1]);center++;
 }
 const fmt=x=>`${x/D}.${(x%D).toString().padStart(60,"0")}`;
 return {lo:[lo,D],hi:[hi,D],min:fmt(lo),max:fmt(hi),states:active.size,center,strongly_connected};
}
for(const f of process.argv.slice(2)){
 const p=JSON.parse(fs.readFileSync(f));const z=audit(p.bans,104);
 // Directed 104-digit bounds must overlap, and refine, the recorded
 // outward-rounded 30-place Python enclosures. No equality within epsilon.
 assert(z.states===p.states && z.center===p.rows.length);
 assert(le(parse(p.lower),z.lo)&&le(z.hi,parse(p.upper))&&le(z.lo,z.hi));
 console.log(JSON.stringify({path:f,states:z.states,center:z.center,strongly_connected:z.strongly_connected,lower:z.min,upper:z.max,refined:true}));
}
