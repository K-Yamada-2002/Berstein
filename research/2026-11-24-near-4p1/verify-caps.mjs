// Independent verification of capped, projected collars from the frozen chart.
// The routes are untrusted; all their windows are checked with continuants.
import {readFileSync} from 'node:fs';
const [graph,routes]=process.argv.slice(2).map(s=>JSON.parse(readFileSync(s)));
const legal=JSON.parse(readFileSync('necessary-complete.json'));
const base='22222222222222';
const box=[[2637n,10000n],[7914n,10000n]];
const plus=([a,b],[c,d])=>[a*d+b*c,b*d];
const higher=([a,b],[c,d])=>a*d>b*c;
const rev=w=>[...w].reverse().join('');
function upper(w){
 let a=1n,b=0n,c=0n,d=1n;
 for(const x of w){let z=BigInt(x);[a,b,c,d]=[b,a+z*b,d,c+z*d];}
 const [x,y]=box[w.length%2===0?1:0];
 return [a*x+b*y,c*x+d*y];
}
function ok(w){
 if(w.length!==15 || legal.some(t=>w.includes(t)))return false;
 const h=plus([BigInt(w[7]),1n],plus(upper(rev(w.slice(0,7))),upper(w.slice(8))));
 return higher([40999n,10000n],h);
}
const candidates=graph.map((r,i)=>[r,i]).filter(([r])=>r.live).map(([r,i])=>i);
if(candidates.length!==936)throw Error('wrong chart');
const A=graph.map(r=>r.edges.filter(([j])=>graph[j].live));
let extent=0;
for(const side of [0,1]){
 const eps=A.map((_,i)=>{
  const S=new Set([i]);
  for(const j of S)for(const [k,d,l] of A[j])if(l!==side)S.add(k);
  return S;
 });
 let N=new Map([['',new Set(candidates)]]);
 for(let i=0;i<14;i++){
  const H=new Map();
  for(const [s,S] of N)for(const j of S)for(const [k,d,l] of A[j]){
   if(l!==side)continue;
   const t=s+d;
   if(!H.has(t))H.set(t,new Set());
   for(const v of eps[k])H.get(t).add(v);
  }
  N=H;
 }
 if(N.size!==7926)throw Error('projection size');
 for(const w of N.keys()){
  if(!Object.hasOwn(routes,w))throw Error('missing route '+w);
  let s=w;
  for(const c of routes[w]){
   if(!ok(s+c))throw Error('invalid route '+w+' '+s+c);
   s=s.slice(1)+c;
  }
  if(s!==base)throw Error('route does not end at all-2');
  extent=Math.max(extent,routes[w].length);
 }
 console.log(JSON.stringify({side,collars:N.size,routes:N.size,cap_length:extent}));
}
