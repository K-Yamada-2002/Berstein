import assert from 'node:assert/strict';
const bad=['313','312131213'],rev=w=>[...w].reverse().join(''),A='123';
const legal=w=>!bad.some(b=>w.includes(b));
const q=(a,b=1n)=>[BigInt(a),BigInt(b)],cmp=([a,b],[c,d])=>a*d-b*c;
const S=10n**24n;
const matrix=(w,p=false)=>[...w].reduce(([a,b,c,d],z)=>{
 let e=BigInt(z);
 return p?[a*e+b,a,c*e+d,c]:[b,a+b*e,d,c+d*e];
},[1n,0n,0n,1n]);
const period='3121213121',D=1444800n;
assert(legal(period+period+period));
for(let i=0;i<period.length;i++)if(period[i]==='3'){
 const [a,b,c,d]=matrix(period.slice(i)+period.slice(0,i),true);
 assert.equal((a+d)**2n-4n*(a*d-b*c),D);assert.equal(c,269n);
}
assert.equal(D,1600n*903n);
const v=4468395301506831016n*10n**6n,B=q(v,S);
assert(v*v*269n**2n<D*S*S&&(v+2n*10n**6n)**2n*269n**2n>D*S*S);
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
assert.deepEqual(leaves.sort(),[['121213121312','121312121312'],['121312121312','121213121312']]);
for(const [a,b] of leaves){
 let w=rev(a)+'3'+b;
 for(let i=0;i<w.length-10;i++)assert.equal(w[i],w[i+10]);
 // The two possible marked phases of the same periodic orbit suffice.
 // Checking 30 successive greedy steps covers full suffix/parity cycles.
 function maximal(prefix,direction,phase){
  const dig=i=>period[((i+phase)%period.length+period.length)%period.length];
  if(![...prefix].every((x,i)=>x===dig(direction*(i+1))))return false;
  let w='3'+prefix;
  for(let i=0;i<30;i++){
   const next=[...(w.length%2?'123':'321')].find(x=>legal(w.slice(-8)+x));
   if(next!==dig((prefix.length+1+i)*direction))return false;
   w+=next;
  }
  return true;
 }
 assert([0,6].some(p=>[-1,1].some(d=>maximal(a,d,p)&&maximal(b,-d,p))));

}
console.log(JSON.stringify({visits,leaves,sharp:'40sqrt(903)/269',period}));
