import assert from 'node:assert/strict';
const t=process.argv[2].split('/');
const g=(a,b)=>b?g(b,a%b):(a<0n?-a:a);
const Q=(a,b=0n,d=1n)=>{let z=g(g(a,b),d)*(d<0n?-1n:1n);return[a/z,b/z,d/z]};
const plus=([a,b,d],[e,f,h])=>Q(a*h+e*d,b*h+f*d,d*h);
const neg=([a,b,d])=>[-a,-b,d];
const sub=(x,y)=>plus(x,neg(y));
const inv=([a,b,d])=>Q(d*a,-d*b,a*a-3n*b*b);
const ss=(a,b)=>{
 if(a>=0n&&b>=0n)return a||b?1:0;
 if(a<=0n&&b<=0n)return -1;
 const i=a*a-3n*b*b;
 return i>0n?(a>0n?1:-1):(b>0n?1:-1)
};
const cmp=(a,b)=>ss(...sub(a,b));
const cf=(w,x)=>[...w].reverse().reduce((p,d)=>inv(plus(Q(BigInt(d)),p)),x);
const l0=Q(-1n,1n,2n),h0=Q(-1n,1n),three=Q(3n), target=Q(BigInt(t[0]),0n,BigInt(t[1]));
const bounds=w=>{const X=[l0,h0].map(x=>cf(w,x)),e=['21','12'];
  if(cmp(X[0],X[1])>0){X.reverse();e.reverse()}return { X,e }};
const f=[['','']];let n=0,L=null,U=null;
while(f.length){
 const[p,q]=f.pop(), {X:a,e:x}=bounds(p), {X:b,e:y}=bounds(q);
 const l=plus(three,plus(a[0],b[0])),r=plus(three,plus(a[1],b[1]));n++;
 if(cmp(r,target)<0){if(!L||cmp(L[0],r)<0)L=[r,p,x[1],q,y[1]];continue}
 if(cmp(target,l)<0){if(!U||cmp(U[0],l)>0)U=[l,p,x[0],q,y[0]];continue}
 assert(p.length<40&&q.length<40,"undecided at depth cap");
 if(cmp(sub(a[1],a[0]),sub(b[1],b[0]))>=0)for(const d of ['1','2'])f.push([p+d,q]);
 else for(const d of ['1','2'])f.push([p,q+d]);
}
const fmt=([x,...r])=>({quadratic:x.map(String),display:(Number(x[0])+Number(x[1])*Math.sqrt(3))/Number(x[2]),tails:r});
assert(L&&U);
console.log(JSON.stringify({target:process.argv[2],searched:n,lower:fmt(L),upper:fmt(U),claim:'maximal gap of 3+C2+C2 only'}));
