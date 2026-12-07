import assert from 'node:assert/strict';
import fs from 'node:fs';
function rd(file){
 const p=fs.readFileSync(file,'utf8').trimEnd().split('\n');
 const [magic,N,E,lo,hi,T,P,root]=p[0].split(' ');
 let k=1+(+T)+(+P)+(+hi)-(+lo)+2;
 const common=p.slice(1,k),S=[];
 for(let i=0;i<+N;i++){
  const q=k+2+Number(p[k+1].split(' ').at(-1));
  const h=p.slice(k,q),a=p.slice(q,q+(+E)).map(w=>{
   const j=w.indexOf(' ');
   return j===-1?null:[+w.slice(0,j),w.slice(j+1)];
  });
  S.push([h,a]);k=q+(+E);
 }
 assert(k===p.length);
 return {N:+N,E:+E,R:+hi-(+lo)+1,T:+T,common,S};
}
const [oldGraph,newGraph,mapFile,oldMask,newMask,oldAffected,newAffected]=process.argv.slice(2);
const G=rd(oldGraph),H=rd(newGraph);
assert(G.E===H.E&&G.R===H.R&&G.T===H.T);
assert.deepEqual(G.common,H.common);
const map=JSON.parse(fs.readFileSync(mapFile,'utf8'));
assert(map.source_states===G.N&&map.states===H.N);
const F=map.source_to_quotient;
assert(F.length===G.N&&new Set(F).size===H.N);
for(let j=0;j<H.N;j++)assert(F[map.representatives[j]]===j);
let arcs=0;
for(let u=0;u<G.N;u++){
 const [x,y]=G.S[u],[p,q]=H.S[F[u]];
 assert.deepEqual(x,p);
 for(let i=0;i<G.E;i++){
  const a=y[i],b=q[i];
  assert((a===null)===(b===null));
  if(a!==null){assert(a[1]===b[1]&&F[a[0]]===b[0]);++arcs;}
 }
}
const a=fs.readFileSync(oldMask), b=fs.readFileSync(newMask);
const d=fs.readFileSync(oldAffected), e=fs.readFileSync(newAffected);
const w=G.R*G.T;
assert(a.length===d.length&&a.length===G.N*G.N*w);
assert(b.length===e.length&&b.length===H.N*H.N*w);
const expect=Buffer.alloc(b.length,0),port=Buffer.alloc(e.length,0);
for(let i=0;i<G.N;i++)for(let j=0;j<G.N;j++){
 const u=(i*G.N+j)*w,v=(F[i]*H.N+F[j])*w;
 for(let k=0;k<w;k++){
  const alive=a[u+k],direct=d[u+k];
  assert((alive===0||alive===1)&&(direct===0||direct===1)&&direct<=alive);
  if(alive){expect[v+k]=1;if(!direct)port[v+k]=1;}
 }
}
assert(b.equals(expect));
let count=0,carried=0;
for(let i=0;i<e.length;i++){
 assert(e[i]===b[i]-port[i]);count+=e[i];carried+=port[i];
}
console.log(JSON.stringify({source_states:G.N,quotient_states:H.N,checked_labeled_transitions:arcs,
   all_frozen_coordinates_equal:true,exact_union_fold:true,exact_disjoint_partition:true,source_carried:carried,direct_rows:count}));
