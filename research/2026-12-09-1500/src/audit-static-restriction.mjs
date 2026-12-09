import assert from 'node:assert/strict';
import fs from 'node:fs';
const [outer,refined,target]=process.argv.slice(2);
const txt=f=>fs.readFileSync(f,'utf8'), meta=p=>JSON.parse(txt(p+'.json'));
function parse(p){
 const a=txt(p+'.dat').trimEnd().split('\n'),h=a[0].split(' ').slice(1).map(Number);
 const[n,e,l,H,T,P]=h;
 let j=1+T+P+H-l+2;
 const head=a.slice(1,j),Q=[];
 while(j<a.length){
  const c=j+2+Number(a[j+1].split(' ').at(-1));Q.push([a.slice(j,c),a.slice(c,c+e)]);j=c+e;
 }
 assert(Q.length===n);return {head,Q,h};
}
const G=parse(outer),F=parse(refined),J=parse(target);
const A=meta(outer),B=meta(refined),C=meta(target);
assert.deepEqual(G.head,J.head);assert.deepEqual(G.h,J.h);
assert.deepEqual(A.ext,B.ext);assert.deepEqual(A.ext,C.ext);
assert.deepEqual(B.additional_bans,[...A.additional_bans,C.static_outward_added]);
const old=new Map(A.copied_base_states.map((k,i)=>[k.join('/'),i]));
const prefix=new Set(['']);
for(const w of A.additional_bans)for(let n=0;n<w.length;n++)prefix.add(w.slice(0,n));
const lift=B.copied_base_states.map(([id,q])=>{
 for(let i=0;i<=q.length;i++){
  const r=q.slice(i);if(!prefix.has(r))continue;
  const k=old.get(id+'/'+r);assert(k!==undefined);return k;
 }});
const inverse=Array.from({length:G.Q.length},()=>[]);
for(let s=0;s<lift.length;s++)inverse[lift[s]].push(s);
assert.deepEqual(inverse,C.static_live_classes);
let over=0,n=0,drops=0;
for(let g=0;g<G.Q.length;g++){
 const [a,b]=G.Q[g], [c,d]=J.Q[g];assert.deepEqual(a,c);assert.equal(b[0],d[0]);
 for(let i=1;i<b.length;i++){
  const [s,...rel]=b[i].split(' '),all=[];
  for(const p of inverse[g]){
   const [q,...tag]=F.Q[p][1][i].split(' ');
   if(q==='-1'){all.push(false);continue;}
   assert(s!=='-1');assert.equal(lift[Number(q)],Number(s));assert.deepEqual(rel,tag);all.push(true);
  }
  if(d[i]!=='-1'){
   assert.equal(b[i],d[i]);assert(all.length>0&&all.every(Boolean));n++;
  } else if(s!=='-1'){drops++;if(all.some(Boolean))over++;}
 }
}
assert(['11133','12132'].every(s=>[...B.forbidden,...B.additional_bans].every(w=>!s.includes(w))));
console.log(JSON.stringify({passed:true,static:G.Q.length,split:F.Q.length,retained:n,removed:drops,strictlyConservative:over}));
