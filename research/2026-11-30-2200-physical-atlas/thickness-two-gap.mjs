import assert from 'node:assert/strict';
const D=2n**52n,S='123';
const modes=[
 ['313'],['131','132','231'],
 ['123','131','133','213','232','233','312','313','321','323','331','332','333'],
 ['131','133','213','223','232','233','312','313','322','323','331','332','333'],
 ['131','133','213','232','233','312','313','323','331','332','333'],
 ['1313','21312','3131','31113'],
];
function floor(n,d){return n/d;}
function ceil(n,d){return (n+d-1n)/d;}
function box(w,b=[D/4n,ceil(4n*D,5n)]){
 let [L,H]=b;
 for(const d0 of [...w].reverse()){
  const d=BigInt(d0);[L,H]=[floor(D*D,d*D+H),ceil(D*D,d*D+L)];
 }
 return [L,H];
}
for(const bans of modes){
 const ok=w=>bans.every(b=>!w.includes(b));
 const K=[...new Set(['',...bans.flatMap(s=>Array.from({length:s.length},(_,i)=>s.slice(0,i)))])].filter(ok).sort((a,b)=>b.length-a.length);
 const key=w=>K.find(c=>w.endsWith(c));const next=(c,d)=>ok(c+d)?key(c+d):null;
 let Live=new Set(K),old;
 do {old=Live;Live=new Set([...old].filter(c=>[...S].some(d=>old.has(next(c,d)))));}while(Live.size!==old.size);
 const paths=new Map();
 for(const c of Live){
  const Q=[[c,'']],reach=new Map([[c,'']]);
  for(const [s,w] of Q)for(const d of S){
   const v=next(s,d);if(Live.has(v)&&!reach.has(v)){reach.set(v,w+d);Q.push([v,w+d]);}
  }
  paths.set(c,reach);
 }
 const words=new Map(),ends=new Map();
 for(const s of Live)for(let p=0;p<2;p++){
  let z=s,w='',max=Boolean(p);
  for(let i=0;i<52;i++){
   const d=[...(max?S:'321')].find(d=>Live.has(next(z,d)));
   z=next(z,d); w+=d;max=!max;
  }
  words.set(s+'#'+p,w);ends.set(s+'#'+p,box(w));
 }
 const results=[];
 for(const c of Live){
  if([...Live].some(s=>!paths.get(s).has(c)))continue;
  const gaps=[],Q=[[c,'']];
  for(const [s,w] of Q){
   const children=[...S].filter(d=>Live.has(next(s,d)));
   const ordered=children.map(d=>{
     const z=next(s,d), a=box(w+d,ends.get(z+'#0')), b=box(w+d,ends.get(z+'#1'));
     return (w.length+1)%2===0?[a,b,d]:[b,a,d];
   }).sort((a,b)=>Number(a[0][0]-b[0][0]));
   for(let k=1;k<ordered.length;k++){
    const A=ordered[k-1],B=ordered[k];assert(A[1][1]<B[0][0]);
    gaps.push([A[1],B[0],w,A[2],B[2]]);
   }
   if(w.length<7)for(const d of children)Q.push([next(s,d),w+d]);
  }
  gaps.sort((a,b)=>Number(a[0][0]-b[0][0]));
  for(let j=0;j<gaps.length;j++){
   for(let k=j+1;k<Math.min(gaps.length,j+32);k++){
    const [A,B,w,d,e]=gaps[j],[C,E,u,f,g]=gaps[k];
    if(B[1]>=C[0])continue;
    // Width bridge≤C_hi−B_lo, left gap≥B_lo−A_hi, right gap≥E_lo−C_hi.
    // Möbius factor for left ratio ≤1; for right ratio ≤(D+E_hi)/(D+B_lo).
    const middle=C[1]-B[0],aN=middle,aD=B[0]-A[1],bN=middle*(D+E[1]),bD=(E[0]-C[1])*(D+B[0]);
    const [N,R]=aN*bD>bN*aD?[aN,aD]:[bN,bD];
    results.push({c,q:N,r:R,first:[w,d,e],second:[u,f,g],raw:[A,B,C,E]});
   }
  }
 }
 const best=results.reduce((a,b)=>a===null||b.q*a.r<a.q*b.r?b:a,null);
 if(!best){console.log(JSON.stringify({bans,best:null}));continue;}
 const {c,q,r,first,second,raw}=best;
 console.log(JSON.stringify({bans,c,first,second,extremes:raw.map(v=>v.map(String)),bound:[q,r].map(String),approx:Number(q)/Number(r),less_than_one:q<r,routes:[...Live].map(s=>[s,paths.get(s).get(c)])}));
}
