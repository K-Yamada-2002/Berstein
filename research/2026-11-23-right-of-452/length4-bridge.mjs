// node bridge.mjs length4.meta.json length4.alive.bin
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
const [metaPath,maskPath]=process.argv.slice(2);
if(!metaPath||!maskPath)throw Error("Expected PR #2 generated meta and unpacked mask");
const meta=JSON.parse(readFileSync(metaPath,"utf8"));
const mask=readFileSync(maskPath);
if(meta.language!=="31313,13131,31213"||meta.keys.length!==30||meta.low!==-140||meta.high!==140
 ||mask.length!==8092800||createHash("sha256").update(mask).digest("hex")!==
 "d941b01198df9309b40c824ad67a9736825576cae3387e680b3769aa7243a644")
 throw Error("Pinned input mismatch");
const cap=(()=>{
const alphabet = "123";
const forbidden = ["31313","13131"];
const reverse = s => [...s].reverse().join("");
const legal = s => !forbidden.some(w=>s.includes(w));
const compare = ([a,b],[c,d]) => a*d-b*c;
const plus = ([a,b],[c,d]) => [a*d+c*b,b*d];
const mul = ([a,b],[c,d]) => [a*c,b*d];
const scale = (a,b,c=1n) => mul(a,[b,c]);
const powr = b => b>=0 ? [51n**BigInt(b),50n**BigInt(b)] : [50n**BigInt(-b),51n**BigInt(-b)];
const ordered = a => a.sort((x,y)=>compare(x,y)<=0n ? -1:1);
const tailLo = [1n,4n],tailHi=[4n,5n];
const cache = new Map();
function cf(word,t) {
 return [...word].reverse().reduce(([a,b],k)=>[b,a+BigInt(k)*b],t);
}
function greedyBox(word,wantMax) {
 const key=word.slice(-4)+":"+wantMax;
 if(cache.has(key))return cache.get(key);
 let state=word.slice(-4), parity=0, ext="";
 for(let i=0;i<42;i++){
  const order=(parity===0)===wantMax?"123":"321";
  const k=[...order].find(k=>legal(state+k));
  ext+=k;state=(state+k).slice(-4);parity^=1;
 }
 const ans=ordered([cf(ext,tailLo),cf(ext,tailHi)]);
 cache.set(key,ans);return ans;
}
function envelope(word) {
 return [greedyBox(word,false)[0],greedyBox(word,true)[1]];
}
function image(word,interval) {return ordered(interval.map(t=>cf(word,t)));}
function continuant(word) {
 let c=0n,d=1n;
 for(const k of word) [c,d]=[d,c+BigInt(k)*d];
 return [c,d];
}
function assert(condition,message){if(!condition)throw Error(message);}
function stateKey(w) {
 const suffix=[4,3,2,1].find(i=>w.length>=i&&forbidden.some(v=>v.startsWith(w.slice(-i))))??0;
 return [suffix,w.length%2,w.slice(-2)];
}
function shape(w) {
 const [c,d]=continuant(w), [n]=stateKey(w);
 const [l,h]=image(reverse(w.slice(-Math.max(2,n))),[tailLo,tailHi]);
 assert(compare([c,d],l)>=0n&&compare([c,d],h)<=0n,"continuant outside shape "+w);
}

function capNear(l,r) {
 let cap=[4n,1n];
 const explicit=(w,i,tL,tR)=>{
  if(w[i]<"3")return;
  const h=plus([BigInt(w[i]),1n],plus(image(reverse(w.slice(0,i)),tL)[1],image(w.slice(i+1),tR)[1]));
  if(compare(h,cap)>0n)cap=h;
 };
 const a=envelope(l),b=envelope(r),W=reverse(l)+"3"+r;
 for(let i=0;i<W.length;i++) if(i!==l.length)explicit(W,i,a,b);
 for(const [core,x,y,tL] of [[W,l,r,a],[reverse(W),r,l,b]]) {
  let rows=[""];
  for(let d=1;d<=7;d++){
   rows=rows.flatMap(p=>[...alphabet].map(k=>p+k)).filter(p=>legal(y+p));
   for(const v of rows)explicit(core+v,core.length+v.length-1,tL,envelope(y+v));
  }
 }
 return cap;
}
function decimal([a,b],up=false) {
 const s=10n**19n,n=(a*s+(up?b-1n:0n))/b;
 return (n/s)+"."+(n%s).toString().padStart(19,"0");
}


 const c=capNear("121313","1311131");
 assert(compare(c,[4517n,1000n])<0n,"Near-window cap");
 assert(16n*41667n*1000n**2n<4512n**2n*181n**2n,"Bulk bound");
 assert(compare(plus([4512n,1000n],[2n,441n]),[4517n,1000n])<0n,"Far-window cap");
 return decimal(c,true);
})();
const verify=(meta,bit)=>{const alphabet = "123";
const forbidden = ["31313","13131","31213"];
const reverse = s => [...s].reverse().join("");
const legal = s => !forbidden.some(w=>s.includes(w));
const compare = ([a,b],[c,d]) => a*d-b*c;
const plus = ([a,b],[c,d]) => [a*d+c*b,b*d];
const mul = ([a,b],[c,d]) => [a*c,b*d];
const scale = (a,b,c=1n) => mul(a,[b,c]);
const powr = b => b>=0 ? [51n**BigInt(b),50n**BigInt(b)] : [50n**BigInt(-b),51n**BigInt(-b)];
const ordered = a => a.sort((x,y)=>compare(x,y)<=0n ? -1:1);
const tailLo = [1n,4n],tailHi=[4n,5n];
const cache = new Map();
function cf(word,t) {
 return [...word].reverse().reduce(([a,b],k)=>[b,a+BigInt(k)*b],t);
}
function greedyBox(word,wantMax) {
 const key=word.slice(-4)+":"+wantMax;
 if(cache.has(key))return cache.get(key);
 let state=word.slice(-4), parity=0, ext="";
 for(let i=0;i<42;i++){
  const order=(parity===0)===wantMax?"123":"321";
  const k=[...order].find(k=>legal(state+k));
  ext+=k;state=(state+k).slice(-4);parity^=1;
 }
 const ans=ordered([cf(ext,tailLo),cf(ext,tailHi)]);
 cache.set(key,ans);return ans;
}
function envelope(word) {
 return [greedyBox(word,false)[0],greedyBox(word,true)[1]];
}
function image(word,interval) {return ordered(interval.map(t=>cf(word,t)));}
function continuant(word) {
 let c=0n,d=1n;
 for(const k of word) [c,d]=[d,c+BigInt(k)*d];
 return [c,d];
}
function assert(condition,message){if(!condition)throw Error(message);}
function stateKey(w) {
 const suffix=[4,3,2,1].find(i=>w.length>=i&&forbidden.some(v=>v.startsWith(w.slice(-i))))??0;
 return [suffix,w.length%2,w.slice(-2)];
}
function shape(w) {
 const [c,d]=continuant(w), [n]=stateKey(w);
 const [l,h]=image(reverse(w.slice(-Math.max(2,n))),[tailLo,tailHi]);
 assert(compare([c,d],l)>=0n&&compare([c,d],h)<=0n,"continuant outside shape "+w);
}
function root(l,r,bin,p,q) {
 assert(legal(l)&&legal(r),"illegal tail");
 shape(l);shape(r);
 const [c,d]=continuant(l),[e,f]=continuant(r);
 const a=greedyBox(l,l.length%2===1),b=greedyBox(r,r.length%2===1);
 const addCD=(u,v,t)=>plus([v,1n],scale(t,u));
 const ratio=(x,y)=>{const A=addCD(c,d,x),B=addCD(e,f,y);return [(A[0]*B[1])**2n,(B[0]*A[1])**2n];};
 const Rlo=ratio(a[0],b[1]),Rhi=ratio(a[1],b[0]);
 assert(compare(Rlo,powr(bin))>=0n&&compare(Rhi,powr(bin+1))<=0n,"wrong derivative bin");
 const bounds=(w)=>[false,true].map(wantMax=>image(w,greedyBox(w,(w.length%2===0)===wantMax)));
 const left=bounds(l),right=bounds(r);
 const S=(k,i)=>plus([3n,1n],plus(left[k][i],right[k][i]));
 const band=(t,i)=>plus(scale(S(0,i),32n-t,32n),scale(S(1,i),t,32n));
 return {l,r,ratio:[Rlo,Rhi],band:[[band(p,0),band(p,1)],[band(q,0),band(q,1)]]};
}

function decimal([a,b],up=false) {
 const s=10n**19n,n=(a*s+(up?b-1n:0n))/b;
 return (n/s)+"."+(n%s).toString().padStart(19,"0");
}

const verifiedRows=[["1213132","1311131",173,74,30,1562494],["13111313","121313",744,124,30,6698526],["1213132","13111313",174,-19,30,1568510],["12131323","13111313",264,83,28,2381052],["12131323","131113132",245,-23,28,2206812],["12131323","13111313",264,83,30,2381054],["12131323","1311131323",248,-125,30,2230526],["121313231","1311131323",518,-58,30,4660510],["1213132313","1311131323",578,35,29,5203005]];
const ancestor=["121313","1311131"];
const initial=[452074150999311n,10n**14n];
const verified=[];
let right=initial;
for(const [l,r,g,b,t,index] of verifiedRows){
 assert((l.startsWith(ancestor[0])&&r.startsWith(ancestor[1]))||
 (r.startsWith(ancestor[0])&&l.startsWith(ancestor[1])),"No noncentral inheritance");
 const ids=[l,r].map(w=>meta.keys.findIndex(([n,p,s])=>JSON.stringify([n,p,s.join("")])===JSON.stringify(stateKey(w))));
 assert(ids.every(k=>k>=0)&&ids[0]*meta.keys.length+ids[1]===g,"Geometry");
 assert(index===((g*281+b+140)*32+t)&&bit(index)===1,"Row is not in mask");
 assert(meta.bands[t].map(s=>{const [a,b="1"]=s.split("/").map(BigInt);return Number(32n*a/BigInt(b));}).join(",")===[t-1,t+1].join(","),"Band convention");
 const z=root(l,r,b,BigInt(t-1),BigInt(t+1));
 assert(compare(z.band[0][1],right)<0n&&compare(z.band[1][0],right)>0n,"No exact overlap or progress");
 right=z.band[1][0];
 verified.push([l,r,g,b,t,index,decimal(z.band[0][1],true),decimal(right)]);
}
assert(compare(right,[452074679392250n,10n**14n])>0n,"Safe displayed endpoint");
return verified;};
console.log({nearCap:cap,rows:verify(meta,i=>mask[i])});
