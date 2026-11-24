// Independent matrix DFS. Equal first digits force heights <=27/7 or >=29/7.
// Split only the wider current hull, using the invariant binary tail enclosure.

const D=10n**14n;
const Rat=v=>BigInt(v.replace(".","").padEnd(15,"0"));
const m0=[1n,0n,0n,1n,0];
const next=([a,b,c,d,n],x)=>[b,a+b*x,d,c+d*x,n+1];
const cmp=([a,b],[c,d])=>a*d-b*c;
const hull=([a,b,c,d])=>{
 const l=[a+3n*b,c+3n*d],h=[3n*a+4n*b,3n*c+4n*d];
 return cmp(l,h)>0n?[h,l]:[l,h];
};
const gap=([[a,b],[c,d]])=>[c*b-a*d,b*d];
const sum=([a,b],[c,d])=>[a*d+b*c,b*d];
const run=(low,high)=>{
 const lo=[Rat(low)-3n*D,D],hi=[Rat(high)-3n*D,D];
 let frontier=[[next(m0,1n),next(m0,2n)]], seen=0, max=0;
 while(frontier.length){
  const [a,b]=frontier.pop(),u=hull(a),v=hull(b);
  seen++;max=Math.max(max,a[4]+b[4]);
  if(cmp(sum(u[0],v[0]),hi)>0n||cmp(sum(u[1],v[1]),lo)<0n) continue;
  if(a[4]+b[4]>=54) throw Error("Depth cap reached with unresolved box.");
  if(cmp(gap(u),gap(v))>0n) frontier.push([next(a,1n),b],[next(a,2n),b]);
  else frontier.push([a,next(b,1n)],[a,next(b,2n)]);
 }
 return {seen,max};
};
for(const [lo,hi] of [
 ["4.10000000394220","4.10000000394291"],
 ["4.10000000988498","4.10000000989021"],
 ["4.10000036676810","4.10000036783810"],
]) console.log(lo,hi,run(lo,hi));
