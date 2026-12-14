import fs from "node:fs";
import assert from "node:assert/strict";
const [data,meta,mask,left,right]=process.argv.slice(2), S=JSON.parse(fs.readFileSync(meta));
const A=fs.readFileSync(mask),Z=fs.readFileSync(data,"utf8").trim().split(/\s+/),D=2n**48n;
assert(Z.shift()==="FREIMAN_DYADIC_GRAPH_V1");
let pos=0;
const intval=()=>BigInt(Z[pos++]), i=()=>Number(intval()), qt=()=>[intval(),D], box=()=>[qt(),qt()];
const n=i(),e=i(),L=i(),H=i(),t=i(),P=i();i();
assert(t===64&&H===-L&&A.length===n*n*H*8);
const bands=Array.from({length:t},box);pos+=3*P;
const grid=Array.from({length:H-L+2},box),geometry=[];
for(let s=0;s<n;s++){
 box();const parity=i(),r=box(),anc=i(),rlen=i(),tails=Array.from({length:rlen},box);
 assert(i()===s);i();i();box();box();box();
 const a=i(),z=i();assert(a===anc);geometry.push({parity,r,x:tails[a],y:tails[z]});
 for(let k=1;k<e;k++){if(i()<0)continue;pos+=10;}
}
assert(pos===Z.length);
const q=(s)=>{const [a,b]=s.split("/");return [BigInt(a),b?BigInt(b):1n];};
const add=([a,b],[c,d])=>[a*d+b*c,b*d];
const sub=([a,b],[c,d])=>[a*d-b*c,b*d];
const mul=([a,b],[c,d])=>[a*c,b*d];
const div=([a,b],[c,d])=>[a*d,b*c];
const sq=x=>mul(x,x),cmp=([a,b],[c,d])=>a*d-b*c;
const inside=(p,[l,r])=>cmp(p,l)>=0n&&cmp(p,r)<=0n;
const rev=w=>[...w].reverse().join('');
const order=(x,y)=>cmp(x,y)<0n?-1:cmp(x,y)>0n?1:0;
const evalCF=(w,x)=>[...w].reduceRight(([a,b],d)=>[b,a+BigInt(d)*b],x);
const cfmat=w=>[...w].reduceRight(([a,b,c,d],x)=>[c,d,a+BigInt(x)*c,b+BigInt(x)*d],[1n,0n,0n,1n]);
const suffixes=[...new Set(S.forbidden.flatMap(x=>Array.from({length:x.length},(_,i)=>x.slice(0,i))))].sort((a,b)=>b.length-a.length);
const key=w=>[suffixes.find(k=>w.endsWith(k)),w.length%2,w.slice(-2)];
const mix=(a,b,t)=>add(mul(a,sub([1n,1n],t)),mul(b,t));
const legal=w=>!S.forbidden.some(x=>w.includes(x));
function side(w,index){
 const v=geometry[index];assert(JSON.stringify(key(w))===JSON.stringify(S.geometry[index]));
 // These marked-root branch prefixes themselves are legal in this language.
 assert(legal(w));const [,,c,d]=cfmat(w);assert(inside([c,d],v.r));
 const Z=(X)=>X.map(x=>evalCF(w,x)).sort(order);
 const Q=v.x.map(x=>sq(add([d,1n],mul([c,1n],x)))).sort(order);
 return [Z(v.x),Z(v.y),Q];
}

const encode = a=>a.map(x=>x.toString()).join('/');
const bounds = ([p,q], up) => {
 const scale=10n**20n;
 const v=(scale*p+(up?q-1n:0n))/q;
 return [v/scale,(v%scale).toString().padStart(20,"0")].join('.');
};
const [a,b]=[left,right];
const li=S.geometry.findIndex(x=>JSON.stringify(x)===JSON.stringify(key(a)));
const ri=S.geometry.findIndex(x=>JSON.stringify(x)===JSON.stringify(key(b)));
assert(li>=0&&ri>=0);
const g=li*n+ri;
const [al,ar,p]=side(a,li),[bl,br,z]=side(b,ri);
const R=[div(p[0],z[1]),div(p[1],z[0])];
let k=null;
for(let j=L;j<0;j++)
 if(cmp(R[0],grid[j-L][1])>=0n&&cmp(R[1],grid[j-L+1][0])<=0n) k=j;
assert(k!==null);
const off=8*(g*H+H+k), maskWord=A.readBigUInt64LE(off);
const u=al.map((x,i)=>add([3n,1n],add(x,bl[i]))),v=ar.map((x,i)=>add([3n,1n],add(x,br[i])));
const yes=i=>(maskWord>>BigInt(i)&1n)===1n;
const atomBand=i=>[mix(u[1],v[1],bands[i][0]),mix(u[0],v[0],bands[i][1])];
const runs=[];
for(let i=0;i<t;i++) if(yes(i)){
 let j=i; while(j+1<t&&yes(j+1)) j++;
 const lo=atomBand(i)[0],hi=atomBand(j)[1];
 runs.push({atoms:[i,j],safe:[bounds(lo,true),bounds(hi,false)]});
 i=j;
}
const at=atomBand(13);
console.log(JSON.stringify({left:a,right:b,g,k,mask:maskWord.toString(16),
 atom13:yes(13),atom13Inner:[bounds(at[0],true),bounds(at[1],false)],runs}));
