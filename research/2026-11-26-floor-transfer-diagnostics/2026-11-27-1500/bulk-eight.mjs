import assert from 'node:assert/strict';
const bad=['313','12131213','31213121'],rev=w=>[...w].reverse().join(''),A='123';
const legal=w=>!bad.some(b=>w.includes(b));
const q=(a,b=1n)=>[BigInt(a),BigInt(b)],cmp=([a,b],[c,d])=>a*d-b*c;
const S=10n**24n;
const matrix=(w,p=false)=>[...w].reduce(([a,b,c,d],z)=>{
 let e=BigInt(z);
 return p?[a*e+b,a,c*e+d,c]:[b,a+b*e,d,c+d*e];
},[1n,0n,0n,1n]);
const period='312121',D=4485n;
assert(legal(period+period+period));
for(let i=0;i<period.length;i++)if(period[i]==='3'){
 const [a,b,c,d]=matrix(period.slice(i)+period.slice(0,i),true);
 assert.equal((a+d)**2n-4n*(a*d-b*c),D);assert.equal(c,15n);
}
assert.equal(D,15n*299n);
const v=4464676173400858569073722n,B=q(v,S);
assert(v*v*15n**2n<D*S*S&&(v+1n)**2n*15n**2n>D*S*S);
const maxMap=(w)=>{
 const [a,b,c,d]=matrix(w);
 return [[5n,19n],[19n,24n]].map(([p,q])=>[a*p+b*q,c*p+d*q]).sort((a,b)=>Number(cmp(a,b)))[1];
};
const mem=new Map();
function tail(prefix){
 let w='3'+prefix;
 while(w.length<=85){
  const a=w.length%2?'123':'321';
  w+=[...a].find(d=>legal(w.slice(-8)+d));
 }
 return maxMap(w.slice(1));
}
function upp(w){if(!mem.has(w))mem.set(w,tail(w));return mem.get(w);}
function U(a,b){const [p,q]=upp(a),[r,s]=upp(b);return [3n*q*s+p*s+r*q,q*s]}
const stack=[['','']],leaves=[];let visits=0;
while(stack.length){
 const [a,b]=stack.pop();++visits;
 if(cmp(U(a,b),B)<0n)continue;
 if(a.length===12&&b.length===12){leaves.push([a,b]);continue;}
 for(const d of A){const p=a.length<=b.length?[a+d,b]:[a,b+d];if(legal(rev(p[0])+'3'+p[1]))stack.push(p);}
}
assert.deepEqual(leaves.sort(),[['121213121213','121213121213']]);
for(const [a,b] of leaves){
 let w=rev(a)+'3'+b;
 for(let i=0;i<w.length-period.length;i++)assert.equal(w[i],w[i+period.length]);
 // Beyond the finite forced arms, lexicographic maxima are the continued periodic tails.
 function maximal(prefix,direction){
  let w='3'+prefix;
  for(let i=0;i<30;i++){
   const next=[...(w.length%2?'123':'321')].find(x=>legal(w.slice(-8)+x));
   const jj=(((prefix.length+1+i)*direction)%period.length+period.length)%period.length;
   if(next!==period[jj])return false;
   w+=next;
  }
  return true;
 }
 const direct=maximal(a,-1)&&maximal(b,1);
 const reversed=maximal(a,1)&&maximal(b,-1);
 const shifted=(A,B)=>{
  const p=period.slice(6)+period.slice(0,6);
  const world=i=>p[(i%p.length+p.length)%p.length];
  return [...A].every((d,j)=>d===world(-j-1))&&[...B].every((d,j)=>d===world(j+1));
 };
 assert(direct||reversed||shifted(a,b)||shifted(b,a));
}
console.log(JSON.stringify({visits,leaves,sharp:'sqrt(299/15)',period}));
