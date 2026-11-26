// Refined finite mesh by two distinct outer binary returns.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import zlib from 'node:zlib';
import crypto from 'node:crypto';
const source=fs.readFileSync(process.argv[2]);
assert(crypto.createHash('sha256').update(source).digest('hex')==='7bff9f304b282010ef0508346822f6b75ea87c87dcb8ee0365e4a3cb4be4db32');
const all=JSON.parse(zlib.gunzipSync(source));
const N=Number(process.argv[3]??1);
assert(N>=0&&N<=5);
const U=10n**100n;
function down(x,y){if(y<0n){x=-x;y=-y;}return(x<0n?x-y+1n:x)/y;}
const up=(x,y)=>-down(-x,y);
const rat=(a,b=1n)=>[down(a*U,b),up(a*U,b)];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const neg=a=>[-a[1],-a[0]];
const sub=(a,b)=>add(a,neg(b));
function hull(a,b,f){
 let lo,hi;
 for(const x of a)for(const y of b){
   const [l,h]=f(x,y);if(lo===undefined||l<lo)lo=l;if(hi===undefined||h>hi)hi=h;
 }
 return[lo,hi];
}
const mul=(a,b)=>hull(a,b,(x,y)=>[down(x*y,U),up(x*y,U)]);
function div(a,b){assert(b[0]>0n||b[1]<0n);return hull(a,b,(x,y)=>[down(x*U,y),up(x*U,y)]);}
const pow=(a,n)=>n<0?div(rat(1n),pow(a,-n)):n===0?rat(1n):mul(a,pow(a,n-1));
function sqrt(t){
 let a=0n,b=t*U;
 while(b-a>1n){const c=(a+b)>>1n;if(c*c<=t*U*U)a=c;else b=c;}
 return[a,b];
}
const digit=d=>[0n,1n,1n,BigInt(d)];
const I=[1n,0n,0n,1n];
const mm=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const M=w=>[...w].reduce((a,d)=>mm(a,digit(d)),I);
const inv=([a,b,c,d])=>[d,-b,-c,a];
const conjugate=(a,b)=>mm(mm(a,b),inv(a));
function act([a,b,c,d],x){return div(add(mul(rat(a),x),rat(b)),add(mul(rat(c),x),rat(d)));}
function extremal(M,R){const t=act(M,[R[0],R[0]]),u=act(M,[R[1],R[1]]);
 return[t[0]<u[0]?t[0]:u[0],t[1]>u[1]?t[1]:u[1]];}
const F12=M('12'),F21=M('21'),R=[-10n,11n,0n,10n],PD='12122',QD='2122',LD='23112311',RD='1111112221';
const eq=(a,b)=>{const j=b.findIndex(x=>x!==0n);return a[j]!==0n&&a.every((x,i)=>x*b[j]===b[i]*a[j]);};
const F=conjugate(M(PD),M(LD)),G=conjugate(M(QD),M(RD));
assert(eq(F,conjugate(R,G)));
assert(eq(F,[-26361n,19540n,-36100n,26759n]));
const alpha=div(sub(rat(1328n),mul(rat(3n),sqrt(11n))),rat(1805n));
const beta=div(add(rat(1328n),mul(rat(3n),sqrt(11n))),rat(1805n));
const dx=sub(alpha,beta), q=rat(11n,10n);
const [a,b,c,d]=F;
for(const t of [alpha,beta]){ const z=act(F,t);assert(z[0]<=t[1]&&t[0]<=z[1]); }
const short=add(mul(rat(c),alpha),rat(d)),long=add(mul(rat(c),beta),rat(d));
const lam=div(long,short);
assert(lam[0]>0n&&lam[1]<rat(7n,10n**6n)[0]);
const h=x=>div(sub(x,alpha),sub(x,beta));
const rt2=sub(sqrt(2n),rat(1n));
const J=[rat(2637n,10000n)[0],rat(7914n,10000n)[1]];
const rule=['131','2313','3132','323','23121','12132','23122','22132','22312','21322'];
const legal=w=>rule.every(x=>!w.includes(x));
const cap=rat(4098n,1000n)[0],num=[...Array(27)].map((_,k)=>[...k.toString(3).padStart(3,'0')].map(d=>Number(d)+1).join(''));
const rev=s=>s.split('').reverse().join('');
for(const w of '123'){const z=act(M(w),J);assert(J[0]<=z[0]&&z[1]<=J[1]);}
for(const x of num)for(const y of num)if(legal(rev(x)+'3'+y))assert(3n*U+extremal(M(x),J)[1]+extremal(M(y),J)[1]<cap);
const dirs=[['12221','22112'],['1221122','2212211']];
let phases=[['','']];
let leaves=[['','']];
for(let i=0;i<N;i++){leaves=leaves.flatMap(([a,b])=>dirs.map(([p,q])=>[a+p+p,b+q+q]));phases.push(...leaves);}
const one=rat(1n),eps=rat(1n,10n**7n),near=rat(1n,10n**8n);
const inside=[alpha[0]-near[1],alpha[1]+near[1]];
const H0=rat(1n,4000n)[1];
assert(rat(7n,10n**6n)[1]*H0 < U*rat(2n,10n**9n)[0]);
assert(div(mul([0n,rat(2n,10n**9n)[1]],neg(dx)),sub(one,rat(2n,10n**9n)))[1]<near[0]);
const data=phases.map(([l,r])=>{
 const X=conjugate(F12,M(l)),Y=conjugate(F21,M(r));
 assert(eq(X,conjugate(R,Y)));
 for(const z of [l,r])assert(!z.includes('3'));
 const den=x=>add(mul(rat(X[2]),x),rat(X[3]));
 assert(den(inside)[0]*den(inside)[1]>0n);
 const d0=div(one,pow(den(alpha),2)),rel=pow(div(den(alpha),den(inside)),2);
 assert(rel[0]>=U-eps[0]&&rel[1]<=U+eps[0]);
 return d0;
});
const hs=[new Map(),new Map()];
function side(w,j){
 if(!hs[j].has(w)){
  assert(w.startsWith(j?'2122111111':'121222311'));
  const [base,bl]=j?[QD,RD]:[PD,LD];
  for(let n=0;n<=2;n++){
   const W=base+bl.repeat(n)+w.slice(base.length)+'22222';
   assert(legal(W));
   // Prefix insertions at position 2 are binary. All banned words
   // contain a 3 and the first four digits beyond the insertion are binary.
   assert(!W.slice(0,6).includes('3'));
  }
  const x=act(M(w),rt2),c=h(j?sub(q,x):x);
  assert(c[0]>-H0&&c[1]<H0);
  hs[j].set(w,c);
 }
 return hs[j].get(w);
}
assert(rule.every(w=>w.includes('3')&&w.length<=5&&!w.includes('22'.repeat(3))));
const f=rat(1n,10n**7n),bot=mul(f,lam),scale=rat(10005n,10000n);
const guardlo=div(bot,scale),guardhi=mul(f,scale);
const powers=new Map();const lamPow=i=>powers.get(i)??(powers.set(i,pow(lam,i)),powers.get(i));
const distortion=rat(11n,10n**8n)[1];
// old F distortion: for n>=1 each factor 1-lambda^n h differs from 1 by <2e-9;
// outer X distortion was checked within 1e-7. Product < 1.1e-7.
const e0=rat(2n,10n**9n)[1];
assert(mul([U-eps[0],U+eps[0]],div(one,pow([U-e0,U+e0],2)))[0] >=U-distortion);
assert(mul([U-eps[0],U+eps[0]],div(one,pow([U-e0,U+e0],2)))[1] <=U+distortion);
for(let j=0;j<2;j++){
 const pts=[];
 for(const [l,r] of all[j]){
  const d0=mul(dx,sub(side(l,0),side(r,1)));
  const s=j?d0:neg(d0);assert(s[0]>0n);
  for(const [k,a] of data.entries()){
   const d=mul(s,a);let e=0,t=d;
   while(t[1]>f[1]){e++;t=mul(d,lamPow(e));}
   while(t[0]<bot[0]){e--;t=mul(d,lamPow(e));}
   for(let k0=e-1;k0<=e+1;k0++){
    const v=mul(d,lamPow(k0));
    if(v[1]>=guardlo[0]&&v[0]<=guardhi[1])pts.push([v[0],v[1],k0,k]);
   }
  }
 }
 pts.sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);
 const f1=mul([pts[0][0],pts[0][1]],[U-distortion,U+distortion]);
 const f2=mul(pts.at(-1).slice(0,2),[U-distortion,U+distortion]);
 let worst=0n,maxShift=1;
 
 for(const [i,row] of pts.entries()){
  if(i){
   const a=up(row[1]*(U+distortion)*U,pts[i-1][0]*(U-distortion));
   if(a>worst)worst=a;
  }
  maxShift=Math.max(maxShift,1-row[2]);
 }
 const envelopeUp=mul(f2,lam);
 // Actual extrema of adjacent annuli have overlapping ranges.
 assert(envelopeUp[0]>f1[1]);
 assert(mul(f1,lam)[1]<f2[0] && f2[1]<2n*f[0]);
 if(N===2){assert(maxShift===5 && worst*10000n<10017n*U);assert(mul(f,lamPow(5))[0]>rat(1n,10n**33n)[1]);}
 assert(f2[0]>f[0]);
 const radius=mul(f,lamPow(maxShift));
 console.log({sign:j?'+':'-',count:pts.length,phaseCount:phases.length,roundedRatioMillionths:Number(up(worst*10n**6n,U)),
    startExponent:maxShift,radiusApprox:Number(radius[0])/Number(U)});
}
