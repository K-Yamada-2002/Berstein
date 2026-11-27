console.log(JSON.stringify((function(){

const limit=10n**18n,J=[[5n,19n],[19n,24n]],digits="123",rev=w=>[...w].reverse().join("");
const add=([a,b],[c,d])=>[a*d+b*c,b*d],cmp=([a,b],[c,d])=>a*d-b*c;
const CF=(w,z)=>[...w].reduceRight(([p,q],d)=>[q,BigInt(d)*q+p],z);
const upper=w=>J.map(t=>CF(w,t)).sort((a,b)=>cmp(a,b)<0n?-1:1)[1];
const named=[["five",["313","31213"],4464676174n],["eight",["313","12131213","31213121"],4464676174n],["nine",["313","312131213"],4468395302n],["seven",["313","1213121"],4445369889n]];
const work=named.map(([label,b,C])=>{
 const legal=w=>!b.some(f=>w.includes(f)); const ctx=w=>P.find(p=>w.endsWith(p));
 const P=[...new Set(b.flatMap(w=>Array.from({length:w.length},(_,j)=>w.slice(0,j))))].sort((a,b)=>b.length-a.length);
 let dist=new Map([["",1n]]);
 for(let k=0;k<40;k++){
  const next=new Map();
  for(const [s,n] of dist)for(const d of digits)if(legal(s+d)){const u=ctx(s+d);next.set(u,(next.get(u)??0n)+n);}
  dist=next;
 }
 let tested=0,maxDepth=0;const nodes=[["",""]];
 for(let p;p=nodes.pop();){
  ++tested; const [x,y]=p;maxDepth=Math.max(maxDepth,x.length+y.length);
  if(!legal(rev(x)+"3"+y))continue;
  const h=add([3n,1n],add(upper(x),upper(y)));
  if(cmp(h,[C,10n**9n])<=0n)continue;
  if(Math.min(x.length,y.length)>=14)throw Error("unchecked");
  for(const d of digits)nodes.push(x.length<=y.length?[x+d,y]:[x,y+d]);
 }
 return {label,rawBound:String(C),tested,maxDepth,count:[...dist.values()].reduce((a,b)=>a+b,0n).toString()};
});
return work;
})(),null,2));
