import fs from 'node:fs';
import assert from 'node:assert/strict';
const rows=fs.readFileSync(process.argv[2],'utf8').trim().split('\n').map(JSON.parse);
const as=([a,b],[c,d])=>a*d-b*c;
const sub=([a,b],[c,d])=>[a*d-b*c,b*d];
const mul=([a,b],[c,d])=>[a*c,b*d];
const div=([a,b],[c,d])=>{assert(c>0n);return [a*d,b*c]};
function cf(w,z){let [a,b]=z;for(const d of [...w].reverse()){[a,b]=[b,BigInt(d)*b+a]}return [a,b]}
function run(row){
 const B=row.bans,A='123',p=Math.max(...B.map(w=>w.length))-1;
 const suf=w=>w.slice(-p);
 const legal=w=>!B.some(b=>w.includes(b));
 let raw=[''];for(let i=0;i<p;i++)raw=raw.flatMap(w=>[...A].map(d=>w+d).filter(legal));
 let S=new Set(raw);const options=w=>[...A].filter(d=>legal(w+d)&&S.has(suf(w+d)));
 for(;;){const s=new Set([...S].filter(w=>options(w).length));if(s.size===S.size)break;S=s}
 function ext(w,wantHi){
  let q=suf(w);assert(S.has(q));let v=w;
  for(let i=0;i<90;i++){const ds=options(q);assert(ds.length);const ascending=wantHi===(v.length%2===0);const d=ascending?ds[0]:ds.at(-1);v+=d;q=suf(q+d)}
  const a=cf(v,[0n,1n]),b=cf(v,[1n,1n]);
  return as(a,b)<0n?[a,b]:[b,a];
 }
 const checks=[];
 for(const z of row.witness){
  let ws=[z.root];assert(S.has(suf(z.root)));
  for(let j=0;j<z.level;j++)ws=ws.flatMap(w=>options(suf(w)).map(d=>w+d));
  const alt=(x,y)=>{for(let j=0;j<x.length;j++)if(x[j]!==y[j])return (Number(x[j])-Number(y[j]))*(j%2===0?-1:1);return 0};
  ws.sort(alt);const j=ws.indexOf(z.left);assert(j>=0&&ws[j+1]===z.right);
  const x=ext(z.left,true),y=ext(z.right,false),L=ext(z.root,false),R=ext(z.root,true);
  const gap=sub(y[0],x[1]);assert(gap[0]>0n);
  const w1=sub(x[1],L[0]),w2=sub(R[1],y[0]);assert(w1[0]>=0n&&w2[0]>=0n);
  checks.push(div(as(w1,w2)<0n?w1:w2,gap));
 }
 const upper=mul(...checks);assert(as(upper,[1n,1n])<0n);
 // Directed rational bound, not an approximate decision.
 const units=10n**12n;const top=(upper[0]*units+upper[1]-1n)/upper[1];
 return {rank:row.rank,upper_1e12:String(top),verified:true,depths:row.witness.map(w=>w.level)};
}
for(const r of rows)console.log(JSON.stringify(run(r)));
