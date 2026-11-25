// Independent prefix projection and per-interval binary searches for D-D.
import {readFileSync} from 'node:fs';
const G=JSON.parse(readFileSync(process.argv[2]));
const target=24,rad=7;
const J=[[2637n,10000n],[7914n,10000n]],r=s=>[...s].reverse().join('');
const sum=([a,b],[c,d])=>[a*d+b*c,b*d];
const neg=([a,b])=>[-a,b];
const cmp=([a,b],[c,d])=>a*d-b*c;
const bound=(w,x)=>[...w].reverse().reduce(([a,b],d)=>[b,a+BigInt(d)*b],x);
const box=w=>J.map((_,i)=>bound(w,J[(w.length%2)^i]));
const dominant=(w,k,s)=>sum([3n,1n],sum(box(r(w.slice(k-rad,k)))[s],box(w.slice(k+1,k+rad+1))[s]));
const edges=G.map(o=>o.edges.filter(([j])=>G[j].live));
let pending=[[0,'','']], starts=new Map(), accepted=0;
function add(M,w,j){
 if(!M.has(w))M.set(w,new Set());
 M.get(w).add(j);
}
while(pending.length){
 const [i,l,r0]=pending.pop();
 if(Math.min(l.length,r0.length)>=14){
  const w=r(l.slice(0,14))+'3'+r0.slice(0,14),p=[];
  for(let k=7;k<=21;k++)if(k!==14&&w[k]==='3')p.push(k);
  if(p.some(k=>cmp(dominant(w,k,0),[41n,10n])>0n))continue;
  if(p.some(k=>cmp(dominant(w,k,1),[4099131n,1000000n])>=0n))throw Error('bad collar');
  add(starts,l,i);accepted++;
 }else for(const [j,d,s] of edges[i])pending.push([j,l+(s?d:''),r0+(s?'':d)]);
}
const eps=G.map((_,i)=>{
 let S=new Set([i]);for(const j of S)for(const [k,d,s] of edges[j])if(!s)S.add(k);
 return S;
});
const prefix=new Map();
const final=new Set();
for(const [w,S] of starts){
 if(w.length>=target){final.add(w.slice(0,target));continue;}
 for(const j of S)add(prefix,w,j);
}
const minN=Math.min(...[...prefix.keys()].map(w=>w.length));
for(let n=minN;n<target;n++){
 for(const [w,S] of prefix)if(w.length===n){
  for(const i of S)for(const j of eps[i])for(const [k,d,s] of edges[j])if(s){
   if(n+1===target)final.add(w+d);else add(prefix,w+d,k);
  }
  prefix.delete(w);
 }
}
if(accepted!==202||final.size!==5571)throw Error('census mismatch');
const V=[...final].map(box).sort((a,b)=>Number(cmp(a[0],b[0])));
const D=[189509n,189512n].map(x=>[x,10n**15n]); // shifted band, without q
for(let k=1;k<V.length;k++)if(cmp(V[k-1][1],V[k][0])>=0n)throw Error('unordered');
function search(D,shallPass){
 for(const I of V){
  const a=sum(I[0],neg(D[1])),b=sum(I[1],neg(D[0]));
  let lo=0,hi=V.length;
  while(lo<hi){
   const m=(lo+hi)>>1;
   if(cmp(V[m][1],a)>=0n)hi=m;else lo=m+1;
  }
  const meet=lo<V.length&&cmp(V[lo][0],b)<=0n;
  if(meet){if(shallPass)throw Error('unexpected splice intersection');return true;}
 }
 return false;
}
if(search(D,true)||!search([[0n,1n],[0n,1n]],false))throw Error('mutation control failed');
console.log(JSON.stringify({depth:target,outerPrefixes:V.length,band:"[4.100000000189509,4.100000000189512]",disjoint:true}));
