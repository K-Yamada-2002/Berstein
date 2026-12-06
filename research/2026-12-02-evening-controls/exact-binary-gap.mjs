import assert from "node:assert/strict";
const [s,t]=process.argv.slice(2);
const parse=s=>{let [a,b="1"]=s.split("/");return [BigInt(a),BigInt(b)]};
const lo=parse(s),hi=parse(t);
const lt=([a,b],[c,d])=>a*d<c*b;
const plus=([a,b],[c,d])=>[a*d+b*c,b*d];
const Z=[3n,1n],A=[1n,3n],B=[3n,4n];
const cf=(v,[e,f])=>{let [a,b,c,d]=v;return [a*e+b*f,c*e+d*f]};
const app=([a,b,c,d],x)=>[b,a+b*x,d,c+d*x];
const I=[1n,0n,0n,1n];
const box=m=>[cf(m,A),cf(m,B)].sort((a,b)=>(lt(a,b)?-1:1));
const fg=[[I,I,0]];let n=0,depth=0;
while(fg.length){
  const [p,q,d]=fg.pop();
  const [a,b]=box(p),[c,e]=box(q);
  const l=plus(Z,plus(a,c)),h=plus(Z,plus(b,e));n++;
  if(lt(h,lo)||lt(hi,l))continue;
  assert(d<32, "remaining box");
  depth=Math.max(depth,d+1);
  for(const u of [1n,2n]) for(const v of [1n,2n]){
    fg.push([app(p,u),app(q,v),d+1]);
  }
}
console.log(JSON.stringify({status:"binary_sum_exclusion_only",interval:[s,t],nodes:n,depth}));
