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
  if(e.length===z.length)return [states.length,e,states];e=z;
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
function check(E,n,cert){
 const S=Array.from({length:n},()=>[]);
 for(const [i,d,j] of E)S[i].push([d,j]);
 let tails=S.map(()=>[[D/4n,4n*D/5n],[D/4n,4n*D/5n]]);
 const child=(d,j)=>{
  const [L,U]=tails[j];return [[R(d,U[1]), R(d,U[0],true)], [R(d,L[1]),R(d,L[0],true)]];
 };
 for(let i=0;i<34;i++)tails=S.map(a=>{
  if(!a.length)return null;
  return a.map(([d,j])=>child(d,j)).reduce((x,y)=>[x[0].map((q,k)=>mn(q,y[0][k])),x[1].map((q,k)=>mx(q,y[1][k]))]);
 });
 function follow(state,w){
  let j=state;
  for(const digit of w){
   const a=S[j].find(([d])=>d===digit);assert(a);j=a[1];
  }
  return j;
 }
 function cylinder(w){
  let [x,y]=tails[follow(cert.state,w)].map(b=>b.slice());
  for(let j=w.length-1;j>=0;j--){
   const d=w[j];
   [x,y]=[[R(d,y[1]),R(d,y[0],true)],[R(d,x[1]),R(d,x[0],true)]];
  }
  return [x,y];
 }
 function gap(p){
  const [u,v]=p;
  assert(u.length===v.length&&u.slice(0,-1).join('')===v.slice(0,-1).join(''));
  const a=u.at(-1),b=v.at(-1),s=follow(cert.state,u.slice(0,-1));
  assert(a!==b&&!S[s].some(([d])=>Math.min(a,b)<d&&d<Math.max(a,b)));
  let L=cylinder(u),R0=cylinder(v);
  if(R0[0][0]<L[0][0])[L,R0]=[R0,L];
  assert(L[1][1]<R0[0][0]);
  return [L[1],R0[0]];
 }
 const [a,b]=gap(cert.small),[c,d]=gap(cert.large);
 const G=b[0]-a[1],Gup=b[1]-a[0],H=d[0]-c[1];
 if(d[1]<=a[0]){
  assert(H>Gup);
  assert((a[1]-d[0])*(D+b[1])<G*(D+d[0]));
 }else{
  assert(b[1]<=c[0]);
  assert(H*(D+a[0])*(D+b[0])>Gup*(D+c[1])*(D+d[1]));
  assert(c[1]-b[0]<G);
 }
}
for(const f of process.argv.slice(2)){
 const B=f.match(/bridge-witnesses-([123-]+)\.json$/)?.[1].split('-');assert(B);
 const z=JSON.parse(fs.readFileSync(f,'utf8'));
 const [n,E,states]=graph(B),K=components(n,E),seen=new Set();
 for(const q of z.certified){
  const ix=(k)=>states.indexOf(z.states[k]);
  const row=q.graph.map(([a,d,b])=>[ix(a),d,ix(b)]);
  let m=0;
  for(const [a,d,b] of row){
   const j=E.findIndex(([A,D,B])=>A===a&&D===d&&B===b);
   assert(j>=0);m|=1<<j;
  }
  assert(K.has(m)&&!seen.has(m));seen.add(m);
  check(row,n,{...q,state:ix(q.state)});
 }
 assert(seen.size+z.unresolved.length===K.size);
 console.log(JSON.stringify({bans:B,independent_certificates:seen.size,all_graphs:K.size,all_true_thickness_lt_one:seen.size===K.size}));
}
