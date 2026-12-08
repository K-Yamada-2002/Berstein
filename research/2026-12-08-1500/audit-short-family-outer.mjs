// Independent adaptive subdivision with residual bounds [0,1] only.
// It does not use either the greedy tail estimator or the other tree's nodes.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const add=([a,b],[c,d])=>[a*d+b*c,b*d];
const cmp=([a,b],[c,d])=>a*d-b*c;
const wid=([l,h])=>add(h,[-l[0],l[1]]);
const surround=([l,h],f)=>[add(l,f[0]),add(h,f[1])];
const target=[11n,10n];
const box=([a,b,c,d])=>cmp([b,d],[a+b,c+d])<0n?[[b,d],[a+b,c+d]]:[[a+b,c+d],[b,d]];
const go=([a,b,c,d],k)=>[b,a+k*b,d,c+k*d];
const m=s=>[...s].reduce((m,z)=>go(m,BigInt(z)),[1n,0n,0n,1n]);
const trials=readFileSync('receipts/short-root-410-family.jsonl','utf8').trim().split('\n').map(JSON.parse).filter(x=>x.gap_certified);
for(const {bans,root,rank} of trials){
 const legs=root.split('/');
 let work=[legs.map(w=>[w,m(w),box(m(w))])], k=0, bl=null,bh=null,maxdepth=0;
 while(work.length&&k<120000) {
   k++;
   const q=work.pop(), [lo,hi]=surround(q[0][2],q[1][2]);
   if(cmp(hi,target)<0n){if(!bl||cmp(bl,hi)<0n)bl=hi;continue;}
   if(cmp(lo,target)>0n){if(!bh||cmp(lo,bh)<0n)bh=lo;continue;}
   const n=cmp(wid(q[0][2]),wid(q[1][2]))>0n?0:1;
   for(const digit of '123'){
     const w=q[n][0]+digit;
     if(bans.some(b=>w.endsWith(b)))continue;
     const j=go(q[n][1],BigInt(digit)), y=q.slice();
     if(w.length>maxdepth)maxdepth=w.length;
     y[n]=[w,j,box(j)];work.push(y);
   }
 }
 if(!work.length){assert(bl&&bh&&cmp(bl,target)<0n&&cmp(target,bh)<0n);}
 console.log(JSON.stringify({rank,bans,root,nodes:k,maxdepth,remaining:work.length,
   passed:!work.length,certified_gap:!work.length?[add(bl,[3n,1n]).map(String),add(bh,[3n,1n]).map(String)]:null}));
}
