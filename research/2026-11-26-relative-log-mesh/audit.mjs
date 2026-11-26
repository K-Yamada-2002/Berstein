// Independent recurrence (prepending digits), check conjugacies directly
// in physical coordinates and verify the matching square-root fields.
import assert from 'node:assert/strict';
const mm=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const cf=w=>[...w].reduceRight(([a,b,c,d],x)=>[c,d,a+BigInt(x)*c,b+BigInt(x)*d],[1n,0n,0n,1n]);
const inv=([a,b,c,d])=>[d,-b,-c,a];
const conj=(a,b)=>mm(mm(a,b),inv(a));
const R=[-10n,11n,0n,10n],X=cf('12'),Y=mm(R,cf('21'));
const pairs=[['12221','22112',13n],['1221122','2212211',185n]];
const det=([a,b,c,d])=>a*d-b*c;
const trace=([a,b,c,d])=>a+d;
for(const [p,q,rad] of pairs){
 const U=cf(p+p),V=cf(q+q);
 assert(det(U)===1n&&det(V)===1n);
 const A=conj(X,U),B=conj(Y,V);
 assert(A.every((x,i)=>x*B[0]===B[i]*A[0]));
 const η=trace(cf(p))/2n;
 assert(η*η-25n*rad===-1n);
 assert(trace(U)===4n*η*η+2n);
 const [a,b,c,d]=U;
 assert(c>0n&&b>0n&&(a-d)**2n+4n*b*c===400n*η*η*rad);
}
assert(pairs[0][0].slice(0,4)==='1222'&&pairs[1][0].slice(0,4)==='1221');
assert(pairs[0][2]!==pairs[1][2]);
console.log('independent exact physical Möbius pairing and expanding eigenvalues passed');
