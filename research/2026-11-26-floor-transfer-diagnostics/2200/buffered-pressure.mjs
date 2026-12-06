import assert from 'node:assert/strict';
const select=(c,d,b,p,q,upper)=>{
  const U=10n**7n, J=10000n;
  const N=(c*b+d*J)**(2n*p), T=U**q*J**(2n*p);
  let l=0n,h=U+1n;
  while(h-l>1n){
    const m=(l+h)/2n;
    if(m**q*N<=T)l=m;else h=m;
  }
  return l+BigInt(upper);
};
const check=(b,p,q,weights,upper)=>{
  const z=[];
  for(let start=1;start<=3;start++){
    let sum=0n, count=0;
    const step=(n,last,[a,b_,c,d])=>{
      if(n===8){sum+=select(c,d,b,p,q,upper)*weights[last-1];count++;return;}
      for(let i=1;i<=3;i++)if(last+i!==4||last===2)step(n+1,i,[b_,a+BigInt(i)*b_,d,c+BigInt(i)*d]);
    };
    step(0,start,[1n,0n,0n,1n]);
    assert(upper ? sum<weights[start-1]*10n**7n : sum>weights[start-1]*10n**7n);
    z.push([count,sum.toString(),(weights[start-1]*10n**7n).toString()]);
  }
  console.log({p:String(p),q:String(q),upper,z});
};
check(7914n,14n,25n,[883n,1000n,467n],false);
check(2637n,59n,100n,[889n,1000n,455n],true);
