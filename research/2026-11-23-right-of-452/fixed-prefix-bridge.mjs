// node finite-prefix-bridge.mjs length4.meta.json length4.alive.bin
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
// Bans apply to appended tails and any occurrence crossing the append boundary.
// Occurrences wholly within a fixed finite prefix are checked at their actual positions.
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
 assert(l.length>=4&&r.length>=4,"missing suffix memory");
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
   rows=rows.flatMap(p=>[...alphabet].map(k=>p+k)).filter(p=>legal((y+p).slice(-5)));
   for(const v of rows)explicit(core+v,core.length+v.length-1,tL,envelope(y+v));
  }
 }
 return cap;
}
const inputs=[["121313112","131113123",102,-33,4,30],["121313112","131113122",94,-5,3,27],["1213131111","131113123",192,-45,3,29],["121313112","131113121",118,34,2,30],["1213131111","131113121",208,22,4,30],["1213131131","1311131331",615,-34,8,30],["121313113","131113133",493,-35,4,30],["121313113","131113132",485,-7,3,27],["121313112","131113133",103,-61,2,30],["121313113","131113131",509,33,2,30],["121313112","131113131",119,7,3,30],["1213131112","131113133",13,-31,2,30],["1213131111","131113131",209,-5,2,30],["121213312","131212311",640,36,3,30],["121213311","131212311",310,4,3,27],["121213312","131212323",642,-72,2,30],["121213321","131212312",351,16,2,27],["121213322","131212311",130,85,2,13],["121213321","131212311",340,48,2,30],["121213311","131212321",311,-39,2,30],["1212133111","131212332",185,-85,2,29],["121213311","131212331",317,-69,2,29],["121213322","131212321",131,42,2,30],["121213321","131212321",341,4,3,27],["121213331","131212323",522,-30,3,30],["121213331","131212322",514,-3,3,27],["121213321","131212332",335,-65,2,29],["121213321","131212331",347,-26,2,27],["12121332131","13121233121",718,2,3,28],["1212133213","1312123313",439,-24,2,29],["1212133213121","1312123313121",868,-24,2,30],["12121332131212","13121233131213",14,-53,2,30],["12121332131213","131212331312121",431,-63,2,29],["12121332131213","13121233131213",434,-24,2,28],["12121332131213","131212331312131",443,-90,17,28],["12121332131213122","13121233131213132",125,-52,2,30]];
const farCap=[4517n,1000n];
assert(16n*41667n*1000n**2n<4512n**2n*181n**2n,"bulk bound");
assert(compare(plus([4512n,1000n],[2n,441n]),farCap)<0n,"far window error");
function geometry(l,r){
 const id=w=>meta.keys.findIndex(([n,p,s])=>JSON.stringify([n,p,s.join("")])===JSON.stringify(stateKey(w)));
 const a=id(l),b=id(r);assert(a>=0&&b>=0,"missing state");return a*30+b;
}
const portion=(s)=>{const [a,b="1"]=s.split("/");return Number(32n*BigInt(a)/BigInt(b));};
let right=[452074679392250n,10n**14n],maxNear=[0n,1n],record=[];
for (const [l,r,g,b,t0,t1] of inputs){
 assert(geometry(l,r)===g&&b>=-140&&b<=140,"wrong root geometry/bin");
 const off=(g*281+b+140)*32;
 const ts=[];for(let t=t0;t<=t1;t++)if(bit(off+t)===1)ts.push(t);
 assert(ts[0]===t0&&ts.at(-1)===t1,"endpoint row missing");
 assert(t0===0?t1===0:ts.every((t,i)=>i===0||t-ts[i-1]<=2),"row bands disconnected");
 for(const t of ts) assert(meta.bands[t].map(portion).join(",")===(t===0?"0,32":[t-1,t+1].join(",")),"wrong interval types");
 const x=root(l,r,b,BigInt(t0?t0-1:0),BigInt(t1?t1+1:32));
 const c=capNear(l,r);
 assert(compare(c,x.band[0][0])<0n&&compare(farCap,x.band[0][0])<0n,"noncentral cap");
 if(compare(c,maxNear)>0n)maxNear=c;
 assert(compare(x.band[0][1],right)<0n&&compare(x.band[1][0],right)>0n,"No strict overlap or step");
 right=x.band[1][0];
 record.push([l,r,g,b,t0,t1,decimal(x.band[0][1],true),decimal(right)]);
}
assert(compare(right,[45207942258570223596n,10n**19n])>0n,"Safe displayed endpoint");
return {maxNear:decimal(maxNear,true),right:decimal(right),record};}
console.log(verify(meta,i=>mask[i]));
