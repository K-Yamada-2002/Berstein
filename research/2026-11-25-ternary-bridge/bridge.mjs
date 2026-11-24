import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
if(process.argv.length!==4)throw Error("usage: node bridge.mjs MASK METADATA");
const data = readFileSync(process.argv[2]==="-" ? 0 : process.argv[2]);
const meta=JSON.parse(readFileSync(process.argv[3],"utf8"));
if (data.length !== 8092800 ||
    createHash("sha256").update(data).digest("hex") !== "d941b01198df9309b40c824ad67a9736825576cae3387e680b3769aa7243a644") {
  throw Error("Unexpected unpacked certificate");
}
const left = [["121233321","131133331",347,-16,27,3124219],["1212333213","1311333312",438,15,26,3943482],["1212333213","13113333121",448,-53,25,4031225],["12123332131","13113333121",718,13,22,6461174],["12123332131","13113333121",718,13,24,6461176],["121233333","131133333",403,15,3,3628739],["121233333","131133333",403,15,5,3628741],["12123333","131133333",283,-120,2,2545378],["12123333","131133333",283,-120,4,2545380],["121233333","131133333",403,15,27,3628763],["121233333","131133333",403,15,28,3628764]];
const right = [["12123333","13113333",279,15,4,2513732],["12123333","13113333",279,15,6,2513734],["1212333","13113333",399,-92,28,3589372],["1212333","13113333",399,-92,30,3589374],["12123333","131133331",287,-52,25,2583545],["12123333","13113333",279,15,29,2513757],["121233213","13113331",495,120,8,4459368],["12123321","13113331",225,-14,5,2027237]];
const gcd=(a,b)=>{a=a<0n?-a:a;while(b){let r=a%b;a=b;b=r;}return a;};
const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return [a/g,b/g];};
const cmp=([a,b],[c,d])=>a*d-c*b, sgn=x=>x<0n?-1:x>0n?1:0, neg=([a,b])=>[-a,b], add=([a,b],[c,d])=>Q(a*d+c*b,b*d),mul=([a,b],[c,d])=>Q(a*c,b*d),inv=([a,b])=>Q(b,a);
const num=([a,b])=>Number(a*10n**30n/b)/1e30;
const lo=(a,b)=>cmp(a,b)<=0n?a:b,hi=(a,b)=>cmp(a,b)>=0n?a:b;
const C=(a,b)=>{const r=Q(a,b);return [r,r];};
const A=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],N=a=>[neg(a[1]),neg(a[0])],S=(a,b)=>A(a,N(b));
const M=(a,b)=>{const x=a.flatMap(p=>b.map(q=>mul(p,q)));return [x.reduce(lo),x.reduce(hi)];};
const I=a=>{if(sgn(a[0][0])*sgn(a[1][0])!==1)throw Error("cross zero");return [inv(a[1]),inv(a[0])];};
const D=(a,b)=>M(a,I(b));
const integerRoot=n=>{let a=0n,b=1n;while(b*b<=n)b*=2n;while(b-a>1n){const m=(a+b)>>1n;if(m*m<=n)a=m;else b=m;}return a;};
const K=10n**45n,s=integerRoot(13n*K*K),sqrt=[Q(s,K),Q(s+1n,K)];
const p=M(S(sqrt,C(3)),C(1,2)),q=M(N(A(sqrt,C(3))),C(1,2)),diff=S(p,q);
const eigen=M(A(C(11),M(C(3),sqrt)),C(1,2)),rho=I(M(eigen,eigen));
const bans=["31313","13131","31213"],ps=[...new Set(bans.flatMap(w=>Array.from({length:w.length},(_,i)=>w.slice(0,i))))].sort((a,b)=>b.length-a.length);
const legal=w=>!bans.some(b=>w.includes(b));const suffix=w=>ps.find(s=>w.endsWith(s));
const key=w=>suffix(w).length+":"+w.length%2+":"+w.slice(-2);
if (bans.some(w=>w.startsWith("2")||w.endsWith("2")||w.includes("22")||w.includes("33"))) throw Error("separator or insertion hypothesis");
let words=[""];const ks=new Set;for(let j=1;j<=5;j++){words=words.flatMap(w=>[..."123"].map(c=>w+c)).filter(legal);if(j>=2)for(const w of words)ks.add(key(w));}
const km=new Map([...ks].sort().map((s,i)=>[s,i]));
if(km.size!==30||meta.language!==bans.join(",")||meta.base!=="51/50"||meta.low!==-140||meta.high!==140||meta.grid!==32||JSON.stringify([...km.keys()])!==JSON.stringify(meta.keys.map(([a,b,w])=>a+":"+b+":"+w.join("")))) throw Error("geometry metadata");
for(let j=0;j<32;j++){
 const actual=meta.bands[j];
 if(!actual||actual.length!==2)throw Error("band missing");
 for(let i=0;i<2;i++){
  const expected=j===0?Q(i):Q(j+(i?1:-1),32n);
  if(cmp(Q(...actual[i].split("/")),expected)!==0n)throw Error("band "+j);
 }
}
const mat=w=>[...w].reduce(([a,b,c,d],digit)=>[b,a+BigInt(digit)*b,d,c+BigInt(digit)*d],[1n,0n,0n,1n]);
function point([a,b,c,d],x){return mul(add(mul(Q(a),x),Q(b)),inv(add(mul(Q(c),x),Q(d))));}
function apply(m,x){const a=point(m,x[0]),b=point(m,x[1]);return [lo(a,b),hi(a,b)];}
function params(w){
 const base=w.slice(0,4),str=w.slice(4),long=base+"33"+str;
 if(!legal(w)||!legal(long)||!str.startsWith("33")||key(w)!==key(long)||suffix(w)!==suffix(long)||str.length<3)throw Error("context "+w);
 const [,,c,d]=mat(base), sm=mat(str), ca=A(M(C(c),p),C(d)), z=S(D(M(C(c),diff),ca),C(1));
 const out=[];
 for(let orientation=0;orientation<2;orientation++){
   const minimize=(orientation===(w.length%2));let st=suffix(w),g="";
   for(let j=0;j<56;j++){const op=[..."123"].filter(x=>legal(st+x));const x=(minimize===(j%2===0))?op.at(-1):op[0];g+=x;st=suffix(st+x);}
   const u=apply(mat(g),[Q(0),Q(1)]),x=apply(sm,u),k=D(S(x,p),S(x,q));
   const den=M(M(ca,A(M(C(sm[2]),u),C(sm[3]))),D(S(x,q),diff));
   out.push({base:mat(base),den,zk:M(z,k),v:D(M(diff,k),M(ca,ca))});
 }
 return out;
}
function prep([l,r,g,b,t,off]){
 if(!l.startsWith("1212")||!r.startsWith("1311")||t<0||t>31||b< -140||b>140)throw Error("root or row range");
 const left=params(l),right=params(r);
 if(g!==30*km.get(key(l))+km.get(key(r))||off!==(g*281+b+140)*32+t||data[off]!==1)throw Error("bit "+l);
 return {l,r,left,right,b,kn:[t===0?0:t-1,t===0?32:t+1]};
}
const L=left.map(prep),R=right.map(prep);
function fun(x,T){return A(C(1),M(x.zk,T));}
function den(x,T){return M(x.den,fun(x,T));}
function off(x,T){return D(x.v,fun(x,T));}
function value(row,idx,T){
 const k=row.kn[idx], amin=A(off(row.left[0],T),off(row.right[0],T)), amax=A(off(row.left[1],T),off(row.right[1],T));
 return A(M(C(32-k,32),amin),M(C(k,32),amax));
}
const power=b=>b<0?Q(50n**BigInt(-b),51n**BigInt(-b)):Q(51n**BigInt(b),50n**BigInt(b));
function certbins(rows){
 let tight=Infinity;
 for(const row of rows)for(const T of [C(0),C(1)]){
  const v=D(den(row.left[0],T),den(row.right[0],T)), sq=M(v,v);
  if(cmp(sq[0],power(row.b))<=0n||cmp(sq[1],power(row.b+1))>=0n)throw Error("bin "+row.l);
  tight=Math.min(tight,num(add(sq[0],neg(power(row.b)))),num(add(power(row.b+1),neg(sq[1]))));
 }
 return tight;
}
let splits=0,lowest=Infinity;
function check(fn,T=[Q(0),Q(1)],depth=0){
 const r=fn(T);if(cmp(r[0],Q(0))>0n){lowest=Math.min(lowest,num(r[0]));return;}
 if(depth===17)throw Error("inequality "+T.map(num)+" "+r.map(num));
 const m=mul(add(...T),Q(1,2));splits++;check(fn,[T[0],m],depth+1);check(fn,[m,T[1]],depth+1);
}
function intra(rows){
 for(let j=0;j<rows.length-1;j++){
  const u=rows[j],v=rows[j+1];
  if(u.l!==v.l||u.r!==v.r||u.kn[1]!==v.kn[0])check(T=>S(value(u,1,T),value(v,0,T)));
  check(T=>S(value(v,1,T),value(u,0,T)));
 }
}
const binSlack=Math.min(certbins(L),certbins(R));
intra(L);intra(R);
check(T=>S(value(L.at(-1),1,T),M(rho,value(L[0],0,M(rho,T)))));
check(T=>S(M(rho,value(L.at(-1),1,M(rho,T))),value(L[0],0,T)));
check(T=>S(M(rho,value(R.at(-1),1,M(rho,T))),value(R[0],0,T)));
check(T=>S(value(R.at(-1),1,T),M(rho,value(R[0],0,M(rho,T)))));
check(T=>N(value(L.at(-1),1,T)));check(T=>value(R[0],0,T));
const center=A(C(3),A(apply(mat("1212"),p),apply(mat("1311"),p)));
const l0=A(center,value(L[0],0,C(1))),r0=A(center,value(R.at(-1),1,C(1)));
if(cmp(l0[1],Q(451050429n,100000000n))>=0n||cmp(r0[0],Q(451050436n,100000000n))<=0n)throw Error("outer endpoints");
const decimal=([a,b],digits=30n)=>{const scale=10n**digits,v=a*scale/b;const x=String(v).padStart(Number(digits)+1,"0");return x.slice(0,-Number(digits))+"."+x.slice(-Number(digits));};
console.log(JSON.stringify({ passed:true, rows:L.length+R.length, center:center.map(v=>decimal(v)), rho:rho.map(v=>decimal(v)),
  l0:l0.map(v=>decimal(v)), r0:r0.map(v=>decimal(v)), lowest, binSlack, splits },null,2));
