// Exact independent IFS separation, invariance, and pressure lower bound.
const C=['1','21','22','232','2332','23332'], S=10n**9n;
const cp=([a,b],[c,d])=>a*d-b*c;
const mat=w=>{let a=1n,b=0n,c=0n,d=1n;for(const k of w)[a,b,c,d]=[b,a+BigInt(k)*b,d,c+BigInt(k)*d];return [a,b,c,d];};
const ev=([a,b,c,d],[p,q])=>[a*p+b*q,c*p+d*q];
function bounds(w,l,h){const m=mat(w),u=ev(m,l),v=ev(m,h);return cp(u,v)<0n?[u,v]:[v,u];}
function ck(b,s){if(!b)throw Error(s);}
for(let i=0;i<C.length;i++){
 const w=C[i],[u,v]=bounds(w,[1n,3n],[3n,4n]);
 ck(cp(u,[1n,3n])>=0n&&cp(v,[3n,4n])<=0n,"invariance");
 for(let j=0;j<C.length;j++){
  ck(!/13|31/.test(w+C[j]),"forbidden join");
  if(i===j)continue;
  ck(!w.startsWith(C[j]),"prefix-free");
  const [x,y]=bounds(C[j],[1n,3n],[3n,4n]);
  ck(cp(v,x)<0n||cp(y,u)<0n,"disjoint images");
 }
}
const tenth=(num,den)=>{let l=0n,r=S+1n;while(r-l>1n){const m=(r+l)/2n;if(m**10n*den<=num)l=m;else r=m;}return l;};
let words=[''];
for(let n=0;n<5;n++)words=words.flatMap(w=>C.map(c=>w+c));
let sum=0n;
for(const w of words){const [,,c,d]=mat(w);sum+=tenth(S**10n*4n**11n,(3n*c+4n*d)**11n);}
ck(sum>S,"pressure lower sum");
console.log({maps:words.length,pressureLowerNumerator:String(sum),denominator:String(S)});
