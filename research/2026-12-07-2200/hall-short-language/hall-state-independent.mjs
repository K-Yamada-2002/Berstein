import assert from 'node:assert/strict';
import fs from 'node:fs';
const D=10n**30n;
const R=(digit,v,up=false)=>{
 const den=BigInt(digit)*D+v;
 return (D*D+(up?den-1n:0n))/den;
};
const mn=(a,b)=>a<b?a:b, mx=(a,b)=>a>b?a:b;
function graph(B){
 const states=[...new Set(B.flatMap(w=>Array.from({length:w.length},(_,i)=>w.slice(0,i))))].filter(p=>!B.some(w=>p.includes(w))).sort();
 let e=[];
 for(const [i,s] of states.entries())for(const d of '123'){
  const q=s+d;if(B.some(w=>q.endsWith(w)))continue;
  let j=0;
  for(const [k,p] of states.entries())if(q.endsWith(p)&&p.length>=states[j].length)j=k;
  assert(q.endsWith(states[j]));
  e.push([i,+d,j]);
 }
 for(;;){
  const l=new Set(e.map(x=>x[0])),r=new Set(e.map(x=>x[2]));
  const z=e.filter(([a,d,b])=>l.has(b)&&r.has(a));
  if(e.length===z.length)return [states.length,e];e=z;
 }
}
function components(n,e){
 const m=e.length,done=new Set();
 for(let t=1;t<(1<<m);t++){
  const adj=Array.from({length:n},()=>[]), rev=adj.map(()=>[]);
  for(let i=0;i<m;i++)if((t>>i)&1){const [a,d,b]=e[i];adj[a].push(b);rev[b].push(a);}
  function reach(start,arc){
   const seen=new Set(), todo=[start];
   while(todo.length){const k=todo.pop();if(seen.has(k))continue;seen.add(k);todo.push(...arc[k]);}
   return seen;
  }
  const checked=new Set();
  for(let i=0;i<n;i++){
   if(checked.has(i)||!adj[i].length||!rev[i].length)continue;
   const f=reach(i,adj), b=reach(i,rev), S=new Set([...f].filter(j=>b.has(j)));
   for(const j of S)checked.add(j);
   let key=0,k=0;
   for(let j=0;j<m;j++)if((t>>j)&1&&S.has(e[j][0])&&S.has(e[j][2])){key|=1<<j;++k;}
   if(k>S.size)done.add(key);
  }
 }
 return done;
}
function fails(n,E){
 const S=Array.from({length:n},()=>[]);
 for(const [i,d,j] of E)S[i].push([d,j]);
 let tails=S.map(()=>[[D/4n,4n*D/5n],[D/4n,4n*D/5n]]);
 const child=(d,j)=>{
  const [L,U]=tails[j];return [[R(d,U[1]), R(d,U[0],true)], [R(d,L[1]),R(d,L[0],true)]];
 };
 for(let i=0;i<20;i++)tails=S.map(a=>{
  if(!a.length)return null;
  return a.map(([d,j])=>child(d,j)).reduce((x,y)=>[x[0].map((q,k)=>mn(q,y[0][k])),x[1].map((q,k)=>mx(q,y[1][k]))]);
 });
 for(const a of S){
  if(a.length<2)continue;
  const X=[...a].sort((x,y)=>y[0]-x[0]).map(([d,j])=>child(d,j));
  function usable(l,k,h){
   const A=X[l][0],B=X[k-1][1],C=X[k][0],H=X[h-1][1];
   const gap=C[0]-B[1];
   assert(gap>0n);
   return (B[1]-A[0])*(D+C[1])>=gap*(D+A[0]) && H[1]-C[0]>=gap;
  }
  let any=false;
  for(let j=1;j<X.length;j++){
   if(usable(0,j,X.length)&&(j!==2||usable(0,1,2))&&(X.length-j!==2||usable(j,j+1,X.length)))any=true;
  }
  if(!any)return true;
 }
 return false;
}
for(const l of fs.readFileSync(process.argv[2],'utf8').trim().split('\n')){
 const src=JSON.parse(l),[n,e]=graph(src.bans.split(','));
 const K=components(n,e);assert(K.size===src.scc_languages);
 for(const k of K)assert(fails(n,e.filter((q,j)=>(k>>j)&1)),[src.bans,k]);
 console.log(JSON.stringify({bans:src.bans,independent_count:K.size,all_uniform_cut_scores_strictly_below_one:true}));
}
