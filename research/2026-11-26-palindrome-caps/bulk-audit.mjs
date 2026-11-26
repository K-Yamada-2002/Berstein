// Read fixed proposed extrema, then independently test all other ceiling
// cylinders and every potentially improving first deviation.
import assert from 'node:assert/strict';
const records=[
 ['1213121','1213122312','13122312','1223121312','23121312',4445369888113743979n],
 ['312131213','121312121312','1312121312','121213121312','1213121312',4468395301506831016n],
 ['12131213121','12131223121312','131223121312','12131223121312','131223121312',4471969231270099869n]
];
const A='123',D=10n**18n,J=[[1n,4n],[4n,5n]], rev=s=>[...s].reverse().join('');
const cf=(w,x)=>[...w].reduceRight(([a,b],d)=>[b,BigInt(d)*b+a],x);
const cmp=([a,b],[c,d])=>a*d-b*c;
const add=([a,b],[c,d])=>[a*d+b*c,b*d];
for(const [rule,p,U,q,V,h] of records){
 const rules=['313',rule],R=p.length;
 assert(q.length===R&&R>=rule.length&&rules.every(t=>t===rev(t)&&!t.includes('22')&&t[0]!=='2'));
 const legal=s=>rules.every(t=>!s.includes(t));
 const hull=w=>J.map(x=>cf(w,x)).sort((a,b)=>cmp(a,b)<0n?-1:1);
 const value=(l,r,i)=>add([3n,1n],add(hull(l)[i],hull(r)[i]));
 assert(legal(rev(p)+'3'+q));
 const pairs=new Set([p+':'+q,q+':'+p]);
 for(const [x,v] of [[p,U],[q,V]]){
  assert(v.length%2===0&&legal('3'+x+v.repeat(4)));
  // The complete suffix context and parity recur at the second repeat.
  assert(v.length>=rules.reduce((l,w)=>Math.max(l,w.length-1),0));
  const s=x+v.repeat(3);
  for(let i=x.length;i<s.length;i++){
   const a='3'+s.slice(0,i), b=s[i];
   for(const d of A)if(i%2?(d>b):(d<b))assert(!legal(a+d));
  }
 }
 const lo=value(p+U.repeat(20),q+V.repeat(20),0), hi=value(p+U.repeat(20),q+V.repeat(20),1);
 assert(cmp(lo,[h,D])>0n&&cmp(hi,[h+1n,D])<0n,'height bracket');
 let count=0;
 function walk(l,r){
  count++;
  if(cmp(value(l,r,1),lo)<0n)return;
  if(l.length===R&&r.length===R){assert(pairs.has(l+':'+r));return;}
  // Advance the shorter arm and prefer right on ties (unlike the generator).
  for(const d of A){
   const [a,b]=l.length<r.length?[l+d,r]:[l,r+d];
   if(legal(rev(a)+'3'+b))walk(a,b);
  }
 }
 walk('','');
 console.log('maximum passed',rule,h.toString(),count);
}
