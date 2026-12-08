// Exact certificate for a gap of 3 + C({1,2}) + C({1,2}).
// This is NOT a gap certificate for the classical spectra.
import assert from 'node:assert/strict';
const add=([a,b,c],[d,e,f])=>[a*f+d*c,b*f+e*c,c*f];
const sign=([a,b,c])=>{
 assert(c>0n);
 if(a>=0n&&b>=0n)return a||b?1:0;
 if(a<=0n&&b<=0n)return a||b?-1:0;
 const x=a*a-3n*b*b;
 return (x>0n?1:x<0n?-1:0)*(a>0n?1:-1);
};
const cmp=(x,[a,b,c])=>sign(add(x,[-a,-b,c]));
const mat=(w)=>[...w].reduce(([a,b,c,d],z)=>[b,a+BigInt(z)*b,d,c+BigInt(z)*d],[1n,0n,0n,1n]);
function aff([a,b,c,d],[p,q,r]){
 const A=a*p+b*r,B=a*q,C=c*p+d*r,E=c*q;
 const z=[(A*C-3n*B*E),(B*C-A*E),C*C-3n*E*E];
 return z[2]<0n?z.map(x=>-x):z;
}
const minTail=[-1n,1n,2n],maxTail=[-1n,1n,1n],T=[3n,0n,1n];
assert.equal(cmp(aff(mat('2'),maxTail),minTail),0);
assert.equal(cmp(aff(mat('1'),minTail),maxTail),0);
let W=[''];
for(let k=0;k<9;++k)W=W.flatMap(w=>[w+'1',w+'2']);
const boxes=W.map(w=>{
 const m=mat(w),l=aff(m,maxTail),h=aff(m,minTail); // odd length
 assert(cmp(l,h)<0);return [w,l,h];
});
const lo=[772644849n,-9247n,187987602n],hi=[2316807437n,51337n,563721622n];
assert(cmp(lo,[411n,0n,100n])<0&&cmp([411n,0n,100n],hi)<0);
let lows=0,ups=0;const witnesses=[];
for(let i=0;i<boxes.length;++i)for(let j=i;j<boxes.length;++j){
 const [u,a,b]=boxes[i],[v,c,d]=boxes[j];
 const x=add(T,add(a,c)),y=add(T,add(b,d));
 if(cmp(y,lo)<=0){
  lows++; if(cmp(y,lo)===0)witnesses[0]=[u,v,'max'];
 }else{
  assert(cmp(x,hi)>=0,JSON.stringify([u,v]));
  ups++; if(cmp(x,hi)===0)witnesses[1]=[u,v,'min'];
 }
}
assert(witnesses[0]&&witnesses[1]);
assert.equal(lows+ups,512*513/2);
console.log(JSON.stringify({passed:true,scope:'exact gap of the isolated center-3, binary arms model only',depth:9,pairs:lows+ups,
 below_pairs:lows,above_pairs:ups,endpoints:[lo.map(String),hi.map(String)],witnesses}));
