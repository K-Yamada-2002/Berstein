'use strict';
console.log(JSON.stringify((function(){
const lo=[410194031n,100000000n],hi=[410194143n,100000000n];
const J=[[5n,19n],[19n,24n]];
const cmp=([p,q],[r,s])=>p*s-r*q;
function matrix(s){
  let a=1n,b=0n,c=0n,d=1n;
  for (const digit of s){const x=BigInt(digit);[a,b,c,d]=[b,a+x*b,d,c+x*d];}
  return [a,b,c,d];
}
function bounds(s,ends=J){
  const [a,b,c,d]=matrix(s);
  const pair=ends.map(([p,q])=>[a*p+b*q,c*p+d*q]);
  return cmp(...pair)<=0n?pair:pair.reverse();
}
function sum([p,q],[r,s]){return [3n*q*s+p*s+r*q,q*s];}
const rev=s=>[...s].reverse().join("");
function height(w,i,ends=J){const a=bounds(rev(w.slice(0,i)),ends),b=bounds(w.slice(i+1),ends);return [sum(a[0],b[0]),sum(a[1],b[1])];}
let level=[["121","211"]];const sizes=[];
for(let d=3;d<=12;d++){
  const live=[];
  const reject=[0,0,0];
  for(const [a,b] of level){
    const w=rev(a)+"3"+b;
    const [l,h]=height(w,d);
    if(cmp(h,lo)<0n){reject[0]++;continue;}
    if(cmp(l,hi)>0n){reject[1]++;continue;}
    const top=cmp(h,hi)<0n?h:hi;
    if([...w].some((x,i)=>x==="3"&&i!==d&&cmp(height(w,i)[0],top)>0n)){reject[2]++;continue;}
    live.push([a,b]);
  }
  sizes.push([d,live.length,reject]);
  level=live.flatMap(([a,b])=>[..."123"].flatMap(x=>[..."123"].map(y=>[a+x,b+y])));
}
if(level.length)throw Error("candidate survived");
const w=rev("12133121")+"3"+"21211222";
const mark=height(w,8,bounds("2".repeat(20)));
const cap=bounds("2".repeat(12));
const upper=[401n,100n];
if(cmp(mark[0],[410194088399402n,100000000000000n])<0n || cmp(mark[1],[410194088399404n,100000000000000n])>0n)throw Error("center");
if([...w].some((x,i)=>x==="3"&&i!==8&&cmp(height(w,i,cap)[1],upper)>=0n))throw Error("competitor");
return {sizes,w,matrices:[matrix("12133121"),matrix("21211222")].map(x=>x.map(String)),capBound:"4.01",lo:String(lo[0]),hi:String(hi[0])};
})(), null, 2));
