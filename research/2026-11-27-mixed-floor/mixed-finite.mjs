import assert from 'node:assert/strict';
const bans=['1313','3131','21312'],J=[[5n,19n],[19n,24n]],A='123',rev=x=>[...x].reverse().join('');
const good=w=>bans.every(b=>!w.includes(b)),Q=(a,b=1n)=>[a,b], cmp=([a,b],[c,d])=>a*d-b*c;
const F=(w,x)=>[...w].reduceRight(([a,b],d)=>[b,a+BigInt(d)*b],x);
const iv=(w,j)=>j.map(x=>F(w,x)).sort((a,b)=>cmp(a,b)<0n?-1:1);
const S=([a,b],[c,d])=>Q(3n*b*d+a*d+b*c,b*d);
const G=[Q(43952n,10000n),Q(43959n,10000n)];
let explored=0,max=0;
const visit=(l,r)=>{
 explored++;
 max=Math.max(max,Math.min(l.length,r.length));
 const a=iv(l,J),b=iv(r,J);
 if(cmp(S(a[0],b[0]),G[1])>0n||cmp(S(a[1],b[1]),G[0])<0n)return;
 assert(l.length!==8||r.length!==8,'unexcluded depth-eight pair');
 const side=l.length<=r.length;
 for(const d of A){const x=side?l+d:l,y=side?r:r+d;
 if(good(side?x:y))visit(x,y);}
};
visit('12','12');
const p='111232',q='133112',B=[Q(1n,3n),Q(3n,4n)];
for(const d of '12')for(const z of B){const e=F(d,z);assert(cmp(e,B[0])>=0n&&cmp(e,B[1])<=0n);}
for(const x of [p,q]){
 assert(good(x));
 // Every new forbidden occurrence would start within four digits of the cut,
 // would have length at most five and would include a 3 from the known prefix.
 let t=[''];for(let i=0;i<4;i++)t=t.flatMap(w=>[w+'1',w+'2']);
 assert(t.every(w=>good(x+w)));
}
const a=iv(p,B),b=iv(q,B),lo=S(a[0],b[0]),hi=S(a[1],b[1]);
assert(cmp(lo,G[0])>0n&&cmp(hi,G[1])<0n);
const pad=w=>w.endsWith('2131')?'1':'';
let suffixes=[''];for(let j=0;j<4;j++)suffixes=suffixes.concat(suffixes.filter(x=>x.length===j).flatMap(w=>[...A].map(d=>w+d).filter(good)));
for(const x of suffixes)for(const y of suffixes)assert(good(x+pad(x)+'22222'+rev(pad(y))+rev(y)));
console.log(JSON.stringify({model_gap:'[4.3952,4.3959]',explored,max_depth:max,windowed_graft:[p,q],marked_H:[lo,hi].map(v=>v.join('/')),pad_context_pairs:suffixes.length**2}));
