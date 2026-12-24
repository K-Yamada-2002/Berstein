// Exact unrestricted local near-4.1 classification, no spectrum interval claim.
import {readFileSync} from 'node:fs';
let f;try{f=readFileSync('necessary-complete.json');}catch{f=readFileSync('../2026-11-24-near-4p1/necessary-complete.json');}const R=JSON.parse(f);
const J=[[2637n,10000n],[7914n,10000n]];
const Q=[[40999999998n,10000000000n],[41000000002n,10000000000n]];
const lo=Q[0],hi=Q[1],D=Number(process.argv[2]??17),cap=1000000;
const rev=w=>w.split('').reverse().join('');
const cf=(w,x)=>[...w].reduceRight(([a,b],d)=>[b,a+BigInt(d)*b],x);
const plus=([a,b],[c,d])=>[a*d+b*c,b*d];
const cmp=([a,b],[c,d])=>a*d-b*c;
const legal=w=>!R.some(t=>w.includes(t));
const cache=new Map();
const I=w=>{if(cache.has(w))return cache.get(w);const a=J.map(x=>cf(w,x));if(w.length%2)a.reverse();cache.set(w,a);return a};
const H=(l,r,i)=>plus([3n,1n],plus(I(l)[i],I(r)[i]));
for(const v of R){
 let yes=false;
 for(let i=0;i<v.length;i++)if(v[i]==='3'&&cmp(H(rev(v.slice(0,i)),v.slice(i+1),0),hi)>0n)yes=true;
 if(!yes)throw Error('not necessary in this band');
}
let F=[['','']];
for(let k=1;k<=D;k++){
 let N=[];
 for(const [l,r] of F)for(const a of '123')for(const b of '123'){
  const p=l+a,q=r+b;if(p>q)continue;
  if(cmp(H(p,q,0),hi)>0n||cmp(H(p,q,1),lo)<0n)continue;
  const w=rev(p)+'3'+q;
  if(!legal(w))continue;
  let x=true;
  for(let i=0;i<w.length;i++)if(i!==k&&w[i]==='3'&&cmp(H(rev(w.slice(0,i)),w.slice(i+1),0),hi)>0n){x=false;break;}
  if(x)N.push([p,q]);
 }
 F=N;
 if(F.length>cap)throw Error('cap at '+k);
 console.log(k,F.length)
}
const radius=Number(process.argv[3]??(D-7));
let upper=[0n,1n],worst=null,above=0;
for(const [l,r] of F){
 const w=rev(l)+'3'+r;
 for(let i=D-radius;i<=D+radius;i++)if(i!==D&&w[i]==='3'){
  const s=H(rev(w.slice(0,i)),w.slice(i+1),1);
  if(cmp(s,upper)>0n){upper=s;worst=[l,r,i-D];}
  if(cmp(s,[4099131n,1000000n])>=0n)above++;
 }
}
console.log('local cap',Number(upper[0])/Number(upper[1]),upper.map(String),worst,'above exact-q cap',above);
if(above===0)console.log('All off-center positions through distance',radius,'are below 4.099131 for actual centered witnesses in q+-2e-10');
