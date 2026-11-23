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
 const s=10n**28n,n=(a*s+(up?b-1n:0n))/b;
 return (n/s)+"."+(n%s).toString().padStart(28,"0");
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
const inputs=[["1212133213121312211","1312123313121313111",310,-9,3,27],["121213321312131222","131212331312131311",36,35,2,30],["121213321312131211","1312123313121313",204,39,2,29],["1212133213121313","1312123313121312",738,5,7,30],["121213321312131311","131212331312131211",186,2,5,29],["121213321312131311","131212331312131212",180,-39,2,30],["12121332131213131113","13121233131213121213",434,-32,2,28],["121213321312131311","131212331312131213",194,-68,17,30],["12121332131213133","1312123313121313",414,110,2,29],["12121332131213132","1312123313121313",174,82,2,30],["1212133213121313231","131212331312131323",518,43,2,28],["12121332131213132","131212331312131311",156,-8,3,29],["1212133213121313111","13121233131213132",305,32,2,30],["1212133213121313113","131212331312131311",486,110,2,13],["121213321312131311","131212331312131311",186,-24,2,30],["12121332131213131113","13121233131213131113",434,-24,2,28],["121213321312131311131","131212331312131311131",713,-24,2,25],["12121332131213131113122","13121233131213131113131",149,-12,3,30],["12121332131213131113121","1312123313121313111313",864,15,2,30],["1212133213121313111313","13121233131213131113121",748,-64,2,30],["12121332131213131113131","13121233131213131113121",898,2,3,22],["1212133213121313111313111","1312123313121313111312121",311,-34,2,30],["1212133213121313111313111","131212331312131311131213",314,5,2,29],["12121332131213131113133","1312123313121313111313",414,110,2,29],["12121332131213131113132","1312123313121313111313",174,82,2,30],["12121332131213131113133","131212331312131311131312",408,-19,4,30],["12121332131213131113131","1312123313121313111313",894,42,2,30],["12121332131213131113131","13121233131213131113131",899,-24,2,24],["121213321312131311131312121","131212331312131311131311121",341,10,3,27],["1212133213121313111313123","1312123313121313111313123",372,-24,3,30],["121213321312131311131312","131212331312131311131312",558,-24,2,30],["121213321312131311131312121","13121233131213131113131212",330,44,2,30],["12121332131213131113131212131","1312123313121313111313121213",704,42,2,27],["12121332131213131113131212131","13121233131213131113131212131",713,-24,2,25],["12121332131213131113131212","13121233131213131113131213",14,-53,2,30],["12121332131213131113131213","131212331312131311131312121",431,-63,2,29],["12121332131213131113131213","13121233131213131113131213",434,-24,2,28],["121213321312131311131312131","131212331312131311131312131",713,-24,2,25],["121213321312131311131312131221","131212331312131311131312131311",216,-12,5,29],["121213321312131311131312131222","131212331312131311131312131311",36,35,2,30],["121213321312131311131312131211","1312123313121313111313121313",204,39,2,29],["1212133213121313111313121313","1312123313121313111313121312",738,5,7,30],["121213321312131311131312131311","131212331312131311131312131211",186,2,5,29],["121213321312131311131312131311","131212331312131311131312131212",180,-39,2,30],["12121332131213131113131213131113","13121233131213131113131213121213",434,-32,2,28],["121213321312131311131312131311","131212331312131311131312131213",194,-68,17,30],["12121332131213131113131213133","1312123313121313111313121313",414,110,2,29],["12121332131213131113131213132","1312123313121313111313121313",174,82,2,30],["1212133213121313111313121313231","131212331312131311131312131323",518,43,2,28],["12121332131213131113131213132","131212331312131311131312131311",156,-8,3,29],["1212133213121313111313121313111","13121233131213131113131213132",305,32,2,30],["1212133213121313111313121313113","131212331312131311131312131311",486,110,2,13],["121213321312131311131312131311","131212331312131311131312131311",186,-24,2,30],["12121332131213131113131213131113","13121233131213131113131213131113",434,-24,2,28],["121213321312131311131312131311131","131212331312131311131312131311131",713,-24,2,25],["121213321312131311131312131311131223","13121233131213131113131213131113132",245,51,2,30],["121213321312131311131312131311131223","131212331312131311131312131311131323",248,-51,2,30]];
const farCap=[4517n,1000n];
assert(16n*41667n*1000n**2n<4512n**2n*181n**2n,"bulk bound");
assert(compare(plus([4512n,1000n],[2n,441n]),farCap)<0n,"far window error");
function geometry(l,r){
 const id=w=>meta.keys.findIndex(([n,p,s])=>JSON.stringify([n,p,s.join("")])===JSON.stringify(stateKey(w)));
 const a=id(l),b=id(r);assert(a>=0&&b>=0,"missing state");return a*30+b;
}
const portion=(s)=>{const [a,b="1"]=s.split("/");return Number(32n*BigInt(a)/BigInt(b));};

function gcd(a,b){a=a<0n?-a:a;while(b){[a,b]=[b,a%b];}return a;}
function rr(a,b=1n){if(b<0n){a=-a;b=-b;}if(!b)throw Error("0 denominator");const g=gcd(a,b);return [a/g,b/g];}
const q0=rr(0n),q1=rr(1n),q2=rr(2n);
const neg=([a,b])=>[-a,b];
const ad=(a,b)=>rr(...plus(a,b)); const su=(a,b)=>ad(a,neg(b));const mu=(a,b)=>rr(...mul(a,b));
const iv=a=>[a,a], ia=(a,b)=>[ad(a[0],b[0]),ad(a[1],b[1])], ins=a=>[neg(a[1]),neg(a[0])], is=(a,b)=>ia(a,ins(b));
const im=(a,b)=>{const z=ordered(a.flatMap(x=>b.map(y=>mu(x,y))));return [z[0],z[3]];};
const iq=(a,b)=>{assert(compare(b[0],q0)>0n,"bad divisor");return im(a,[[b[1][1],b[1][0]],[b[0][1],b[0][0]]]);};
const iz=a=>im(a,a);
const mat=w=>{let a=1n,b=0n,c=0n,d=1n;for(const k of w)[a,b,c,d]=[b,a+b*BigInt(k),d,c+d*BigInt(k)];return [a,b,c,d];};
const prefL="121213321312131",prefR="131212331312131",period="311131312131";
// Identify this exact continued-fraction limit with the left endpoint emitted
// by earlier-maximal-gap.mjs; these are equal infinite words, not a decimal test.
const gapPreL="1212133213121313111",gapPreR="1312123313121313111",gapPeriod="313121313111";
const shift=gapPreL.length-prefL.length;
assert(gapPreL===prefL+period.slice(0,shift)&&gapPreR===prefR+period.slice(0,shift)
 &&gapPeriod===period.slice(shift)+period.slice(0,shift),"Not the earlier gap endpoint");

const [aa,bb,cc,dd]=mat(period), Z=image(period.repeat(9),[tailLo,tailHi]);
const La=ia(im(iv(rr(cc)),Z),iv(rr(dd))), rate=iq(iv(q1),iz(La)), kap=iq(iv(rr(cc)),is(im(iv(q2),La),iv(rr(aa+dd))));
const U=[q0,rate[1]];
function params(p){
 const [,,c,d]=mat(p),D=ia(im(iv(rr(c)),Z),iv(rr(d)));
 const K=ia(kap,im(is(iq(iv(rr(c)),D),kap),U));
 return {D,K};
}
const PL=params(prefL),PR=params(prefR);
const H=(t,x)=>ia(iv(q1),im(x.K,is(t,Z)));
const X=(t,x)=>iq(is(Z,t),im(iz(x.D),H(t,x)));
function ends(w,s,p){
 const low=image(s,greedyBox(w,w.length%2===0)), high=image(s,greedyBox(w,w.length%2===1));
 // p has odd parity, so center lower is at greater inside tail;
 // transform each interval enclosing an endpoint individually.
 const [a,b]=[high,low];
 return [X(a,p),X(b,p)];
}
function deriv(w,s,p){
 const tail=greedyBox(w,w.length%2===1),t=image(s,tail),[,,c,d]=mat(s);
 const dt=ia(im(iv(rr(c)),tail),iv(rr(d)));
 return im(im(p.D,dt),H(t,p));
}
function blend(a,b,k){return ia(im(a,iv(rr(32n-k,32n))),im(b,iv(rr(k,32n))));}
let prior=null, first=null, num=0;
for(const [l,r,g,b,t0,t1] of inputs.slice(0,45)){
 assert(l.startsWith(prefL)&&r.startsWith(prefR),"Bad prefix");
 const ls=l.slice(15),rs=r.slice(15);
 // The common period ends with the same four symbols as the original prefixes.
 assert((prefL+period+ls).slice(-4)===l.slice(-4)&&(prefR+period+rs).slice(-4)===r.slice(-4),"Changed suffix");
 const ratio=iz(iq(deriv(l,ls,PL),deriv(r,rs,PR)));
 assert(compare(ratio[0],powr(b))>=0n&&compare(ratio[1],powr(b+1))<=0n,"Uniform bin "+num);
 const [a,h]=ends(l,ls,PL),[c,d]=ends(r,rs,PR),lo=ia(a,c),hi=ia(h,d);
 const L=blend(lo,hi,BigInt(t0-1)),R=blend(lo,hi,BigInt(t1+1));
 assert(compare(L[1],R[0])<0n,"Reversed interval "+num);
 if(prior) assert(compare(L[1],prior[0])<0n&&compare(R[0],prior[1])>0n,"Robust overlap/progress failure "+num);
 else first=L;
 prior=R;
 ++num;
}
assert(compare(im(rate,first)[1],prior[0])<0n,"Annuli fail strict overlap");
console.log("Uniform normalized bin, overlap and scale-link pass",num);

let right=[45207942258570223596n,10n**19n],maxNear=[0n,1n],record=[];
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
assert(compare(right,[45207942258920013776966n,10n**22n])>0n,"Safe displayed endpoint");

const alpha=ia(iv(rr(3n)),ia(image(prefL,Z),image(prefR,Z)));
const startOne=ia(alpha,im(rate,first)),endOne=ia(alpha,im(rate,prior));
assert(compare(startOne[1],right)<0n&&compare(endOne[0],right)>0n,"Base fails to overlap annulus n=1");
// For a cylinder of 20 digits the continuant denominator is at least F_21.
const windowError=rr(2n,10946n**2n);
// Verify the local-window representation including both boundary tails. For all n>=5,
// a window cannot span the 60-digit periodic insert. Windows meeting the two inner
// junctions are unchanged, those meeting an outer junction use the final copies,
// and away from junctions all periodic phases already occur in the five-copy case.
function localSketches(a,b) {
  const physical=reverse(a)+"3"+b, S=new Set();
  for(let i=-7;i<physical.length+7;i++){
    if(i===a.length)continue;
    const s=[];
    for(let j=i-20;j<=i+20;j++)s.push(j<0?"L"+(-j):j>=physical.length?"R"+(j+1-physical.length):physical[j]);
    S.add(s.join(","));
  }
  return S;
}
for(const [l,r] of inputs.slice(0,45)){
  const w=(n)=>localSketches(prefL+period.repeat(n)+l.slice(15),prefR+period.repeat(n)+r.slice(15));
  const w5=w(5);
  for(let n=6;n<=7;n++)for(const s of w(n))assert(w5.has(s),"unrepresented local window");
}
const capBound=rr(452079n,100000n);
let maxN=[0n,1n];
for(let n=1;n<=5;n++){
  for(const [l,r] of inputs.slice(0,45)){
    const a=prefL+period.repeat(n)+l.slice(15),b=prefR+period.repeat(n)+r.slice(15);
    // Exact continuation keys and continuant shape at references.
    assert(JSON.stringify(stateKey(a))===JSON.stringify(stateKey(l))&&JSON.stringify(stateKey(b))===JSON.stringify(stateKey(r)),"state change");
    shape(a);shape(b);
    const c=capNear(a,b);if(compare(c,maxN)>0n)maxN=c;
    assert(compare(ad(c,windowError),capBound)<0n,"noncentral radius transfer");
  }
  console.log("annulus reference n",n,"verified",decimal(maxN,true));
}
assert(compare(startOne[0],capBound)>0n,"Annulus not safely above uniform noncentral bound");
console.log("Base to annulus strict overlap and uniform off-center bounds pass", decimal(alpha[0]),decimal(alpha[1],true));
return {maxNear:decimal(maxNear,true),right:decimal(right),record};}
console.log(verify(meta,i=>mask[i]));
