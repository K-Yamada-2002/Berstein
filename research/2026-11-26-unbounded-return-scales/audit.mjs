// Independent replay. Use the group cardinality rather than
// calculating the order, and reconstruct the physical conjugacy.
import assert from 'node:assert/strict';
const I=[1n,0n,0n,1n];
const mm=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const adj=([a,b,c,d])=>[d,-b,-c,a];
const cf=w=>[...w].reduceRight(([a,b,c,d],x)=>[c,d,a+BigInt(x)*c,b+BigInt(x)*d],I);
const eq=(A,B)=>A.every((a,i)=>A.every((b,j)=>a*B[j]===b*B[i]));
const tr=([a,b,c,d])=>a+d, det=([a,b,c,d])=>a*d-b*c;
const X=cf('12'),Y=mm([-10n,11n,0n,10n],cf('21'));
const conj=(s,M)=>mm(mm(s,M),adj(s));
const A=cf('12221'),B=cf('1221122');
assert(eq(conj(X,A),conj(Y,cf('22112')))&&eq(conj(X,B),conj(Y,cf('2212211'))));
const [c,d,e,f]=mm(adj(A).map(x=>-x),B),N=[c-1n,d,e,f-1n],AA=mm(A,A);
assert(det(A)===-1n&&det(B)===-1n&&mm(N,N).every(x=>x===0n));
assert(tr(AA)===1298n&&tr(mm(AA,N))===3600n);
const mod=(x,m)=>(x%m+m)%m;
const mmc=(A,B,p)=>mm(A,B).map(x=>mod(x,p));
function pw(a,k,m){let x=I;for(;k>0n;k>>=1n){if(k&1n)x=mmc(x,a,m);a=mmc(a,a,m);}return x;}
const discr=(o,j,m)=>tr(mmc(pw(A,2n,m),pw(mmc(pw(A,o-1n,m),B,m),j,m),m))**2n-4n;
const rows=[];
for(let t=7;t<500&&rows.length<6;t+=2){
 if(Array.from({length:Math.floor(Math.sqrt(t))-1},(_,i)=>i+2).some(z=>t%z===0))continue;
 const p=BigInt(t),m=p*p;
 if(rows.some(([_,o,j])=>discr(o,j,p)%p===0n))continue;
 const o=p**4n*(p*p-1n)*(p*p-p);
 assert(o%2n===0n&&String(pw(A,o,m))===String(I));
 let j=0n;while(mod(1298n+3600n*j,m)!==2n+p){j++;assert(j<m);}
 assert(mod(discr(o,j,m),m)===4n*p);
 rows.push([p,o,j]);
}
assert(rows.length===6);
console.log(rows.map(x=>x.map(String)));
