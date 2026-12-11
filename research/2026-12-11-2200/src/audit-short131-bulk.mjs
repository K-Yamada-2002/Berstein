import assert from 'node:assert/strict';
// Q(sqrt(10)), triples [constant numerator, radical numerator, denominator].
const add=([a,b,c],[d,e,f])=>[a*f+c*d,b*f+c*e,c*f];
const eq=([a,b,c],[d,e,f])=>a*f===d*c&&b*f===e*c;
const scalar=d=>[BigInt(d),0n,1n];
function positive([a,b,c]){
 assert(c>0n);
 if(a>=0n&&b>=0n)return a>0n||b>0n;
 if(a<=0n&&b<=0n)return false;
 return a>0n?a*a>10n*b*b:10n*b*b>a*a;
}
const lt=(x,[a,b,c])=>positive(add([a,b,c],[-x[0],-x[1],x[2]]));
const app=(d,[a,b,c])=>{
 const n=a+BigInt(d)*c,m=n*n-10n*b*b,k=m<0n?-1n:1n;
 return [k*c*n,-k*c*b,k*m];
};
const evalCF=(w,z)=>[...w].reduceRight((a,d)=>app(d,a),z);
const certs=[
 ['13','2313',[-5n,2n,3n],[-4n,2n,3n]],
 ['23','1323',[-4n,2n,3n],[-5n,2n,3n]],
 ['331','3231',[-2n,1n,4n],[5n,-1n,6n]],
];
for(const [u,v,t,w] of certs){
 assert(positive(t)&&lt(t,scalar(1))&&eq(evalCF(v,t),t)&&eq(evalCF(u,t),w));
 const word=u+v.repeat(3);assert(!word.includes('131'));
 for(let i=1;i<word.length;i++){
  const prefix=word.slice(0,i),best=[...(i%2?'321':'123')].find(d=>!(prefix+d).endsWith('131'));
  assert(best===word[i]);
 }
}
const heights=[];
const M=[0n,4n,3n];
for(let i=0;i<3;i++)for(let j=i;j<3;j++){
 if(i===0&&j===0)continue; // 131 across the mark.
 const h=add(scalar(3),add(certs[i][3],certs[j][3]));
 assert(i===0&&j===1?eq(h,M):lt(h,M));
 heights.push([i+1,j+1]);
}
assert(lt([4216370213557839109n,0n,10n**18n],M)&&lt(M,[4216370213557839110n,0n,10n**18n]));
console.log(JSON.stringify({compared_pairs:heights,bulk_maximum:'4 sqrt(10) / 3',two_exact_periodic_arms:['13(2313)*','23(1323)*'],verified:true}));
