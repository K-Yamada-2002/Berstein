import assert from 'node:assert/strict';
const fold=(w,x)=>[...w].reduceRight(([p,q],d)=>[q,p+BigInt(d)*q],x);
const add=([a,b],[c,d])=>[a*d+b*c,b*d], cmp=([a,b],[c,d])=>a*d-b*c;
const J=[[365n,1000n],[733n,1000n]], three=[3n,1n];
let probes=0;
for(let n=0;n<=24;n++){
  const center='3121'.repeat(n)+'3'+'1213'.repeat(n);
  assert(!center.includes('313'));
  const j=4*n;
  for(const x of J)for(const y of J){
    const h=i=>add(three,add(fold([...center.slice(0,i)].reverse().join(''),x),fold(center.slice(i+1),y)));
    const [a,b]=h(j);
    assert(a*a<20n*b*b&&a*5n>18n*b);
    for(let k=0;k<center.length;k+=4){
      assert(center[k]==='3');
      if(k!==j){assert(cmp([a,b],h(k))>0n);probes++;}
    }
  }
}
console.log('Independent guarded-center rational corner checks:',probes);
