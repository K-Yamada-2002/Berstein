// Audits all noncentral positions using a separate sharp bulk proof.
import fs from 'node:fs';
import assert from 'node:assert/strict';
const Q=(a,b=1n)=>[BigInt(a),BigInt(b)], cmp=([a,b],[c,d])=>a*d-b*c;
const sum=([a,b],[c,d])=>[a*d+b*c,b*d], value=x=>Q(...x.split('/'));
const add3=(a,b)=>sum(Q(3),sum(a,b));
const h9=Q(4464676173400858570n,10n**18n),J=[Q(5,19),Q(19,24)];
const F=['313','12131213','31213121'],A='123',rev=w=>[...w].reverse().join('');
const legal=w=>!F.some(b=>w.includes(b));
function fold(w,z){for(let i=w.length-1;i>=0;i--)z=[z[1],BigInt(w[i])*z[1]+z[0]];return z;}
function rejectEnd(a){return !legal(a.slice(-8));}
function min4(a,b){return cmp(a,b)<0n?a:b;}
function max4(a,b){return cmp(a,b)>0n?a:b;}
let memo=new Map();
function upper(w){if(memo.has(w))return memo.get(w);
 const v=max4(...J.map(t=>fold(w,t)));memo.set(w,v);return v;
}
let prime=new Map();
function greedy(s,odd){
 s=s.slice(-8);let key=s+'|'+odd;if(prime.has(key))return prime.get(key);
 let out='';for(let j=0;j<39;j++){
  const L=(odd!==(j%2===1))?'321':'123';
  const d=[...L].find(d=>legal(s+d));
  assert(d);out+=d;s=(s+d).slice(-8);
 }
 prime.set(key,out);return out;
}
const U=(w,s)=>upper(w+greedy(s,w.length%2===1));
const one=U('','3');
const globalCap=Q(4464676190000000n,10n**15n);
const globalRadius=14;
let background=null;
function verifyBackground(){
 if(background!==null)return background;
 let visited=0;const queue=[['','']];
 while(queue.length){
  const [l,r]=queue.pop();++visited;
  if(cmp(add3(upper(l),upper(r)),globalCap)<=0n)continue;
  if(l.length===globalRadius&&r.length===globalRadius)throw Error('unsafe bulk window '+[l,r]);
  for(const d of A){
   const [a,b]=l.length<=r.length?[l+d,r]:[l,r+d];
   if(legal(rev(a)+'3'+b))queue.push([a,b]);
  }
 }
 return background=visited;
}
export function guard(l,r,C){
 assert(legal(l)&&legal(r)&&cmp(C,h9)>0n);
 let fibA=0n,fibB=1n,rad=0;
 for(;rad<31;rad++){
  if(cmp(sum(h9,Q(2n,fibB*fibB)),C)<=0n)break;
  [fibA,fibB]=[fibB,fibA+fibB];
 }
 if(rad>globalRadius&&cmp(globalCap,C)<=0n){rad=globalRadius;verifyBackground();}
 if(rad===31)return {pass:false,rad,reason:'too deep'};
 const W=rev(l)+'3'+r;
 let visited=0,nChecked=0,current,cap=Q(0);
 const record=(x,why)=>{
   nChecked++;
   if(cmp(x,cap)>0n){cap=x;current=why;}
   return cmp(x,C)<=0n;
 };
 for (let i=0;i<W.length;i++)if(i!==l.length&&W[i]==='3'){
   if(!record(add3(U(rev(W.slice(0,i)),l),U(W.slice(i+1),r)),['core',i]))
     return {pass:false,rad,reason:current,cap:cap.map(String)};
 }
 for(const [a,b] of [[l,r],[r,l]]){
  // z is the exposed word looking from an outward competitor back toward the core.
  const block=rev(a)+'3'+b,work=[''];
  while(work.length){
   const z=work.pop();++visited;
   if(cmp(add3(upper(z),one),C)<=0n)continue;
   const w=a+rev(z)+'3';
   if(legal(w)&&!record(add3(U(z+block,b),U('',w)),[a,z]))
      return {pass:false,rad,reason:current,cap:cap.map(String)};
   if(z.length+1<rad)for(const d of A)if(legal('3'+z+d))work.push(z+d);
  }
 }
 return {pass:true,rad,visited,nChecked,maxNear:cap.map(String),cut:[String(C[0]),String(C[1])]};
}
if(process.argv[2]){
 const I=JSON.parse(fs.readFileSync(process.argv[2])), out=[], seen=new Map();
 for(const [L,H,a,b,g,k,t,j] of I.chain){
   const s=[a,b,L].join('|');let z=seen.get(s);
   if(!z){z=guard(a,b,value(L));seen.set(s,z);}
   out.push({L,H,a,b,g,k,t,j,...z});
   if(!z.pass){
     console.log(JSON.stringify({firstFailure:out.at(-1),priorPassed:out.length-1}));
     if(process.argv[4]!=='all')break;
   }
 }
 if(process.argv[3]) fs.writeFileSync(process.argv[3],JSON.stringify(out,null,2)+'\n');
 console.log(JSON.stringify({verifiedRows:out.filter(x=>x.pass).length,total:I.chain.length,bulkRawNodes:background}));
}
