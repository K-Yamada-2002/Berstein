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

// This replay uses already accepted types from verify-freiman-constant, commit
// 3d149dc34f94e67fee0bd2a9a51642a9ba8fd537, old/certificates/roots.json.
// Geometry/bin 593/-32 supplies [1/32,29/32] from its declared old root.
// Geometry/bin 550/-36 types 2..28 supply [1/32,29/32]; donor 12131/13122.
// Geometry/bin 247/-131 types 7..12 supply [6/32,13/32]; donor 121333/1312333.
const old=root("121313","1311131",-32,1n,29n);
const attached=root("121212131","131212122",-36,1n,29n);
const separate=root("121313223133","1311131323333",-131,6n,13n);
const keys=(o)=>[stateKey(o.l),stateKey(o.r)];
assert(JSON.stringify(keys(attached))===JSON.stringify([[3,1,"31"],[0,1,"22"]]),"Wrong states for geometry 550");
assert(JSON.stringify(keys(separate))===JSON.stringify([[1,0,"33"],[1,1,"33"]]),"Wrong states for geometry 247");
const far=[4517n,1000n];
// A radius-7 window wholly within a legal tail admits legal 2s on both ends.
// Its height differs from the legal comparison by at most 2/F_8^2=2/441.
assert(16n*41667n*1000n**2n<4512n**2n*181n**2n,"Bulk bound");
assert(compare(plus([4512n,1000n],[2n,441n]),far)<0n,"Far window error");
for(const o of [old,attached,separate]){
 const n=capNear(o.l,o.r);
 assert(compare(n,o.band[0][0])<0n&&compare(far,o.band[0][0])<0n,"Offcenter cap");
 console.log(o.l,o.r,o.ratio.map(z=>decimal(z)),o.band.map(z=>z.map(x=>decimal(x))),decimal(n,true));
}
assert(compare(attached.band[0][1],old.band[1][0])<0n,"No overlap");
assert(compare(attached.band[1][0],[452074150999311n,10n**14n])>0n,"Display endpoint out of range");
assert(compare(attached.band[1][1],separate.band[0][0])<0n,"Displayed bands already connected");
