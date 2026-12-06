import fs from 'node:fs';
import assert from 'node:assert/strict';
const [results,folder]=process.argv.slice(2);
const js=f=>JSON.parse(fs.readFileSync(f,'utf8'));
const all=js(results).gaps.sort((a,b)=>b.width-a.width);
const frac=x=>String(x).split('/').map(BigInt);
const order=([a,b],[c,d])=>a*d-c*b;
const plus=([a,b],[c,d])=>[a*d+b*c,b*d];
const sub=(x,[a,b])=>plus(x,[-a,b]);
const mul=([a,b],i,j)=>[a*i,b*j];
const twoSided=(a,b)=>plus([3n,1n],plus(a,b));
function outer(word){
 let a=1n,b=0n,c=0n,d=1n;
 for(const t of word){const k=BigInt(t);[a,b,c,d]=[b,a+k*b,d,c+k*d];}
 const x=[a+4n*b,c+4n*d],y=[4n*a+5n*b,4n*c+5n*d];
 return order(x,y)<0n?[x,y]:[y,x];
}
const example=[];let points=0,comparisons=0;
for(let i=0;i<all.length;++i){
 const G=all[i];const rows=fs.readFileSync(folder+'/gap-'+i+'.txt','utf8').trim().split('\n');
 const min=frac(G.lower),max=frac(G.upper);assert(order(min,max)<0n&&rows.length===8);
 const seen=new Set();
 for(const [idx,ls,rs] of rows.map(x=>x.split(' '))){
  const sep='2'.repeat(141),word=sep+[...ls].reverse().join('')+'3'+rs,n=word.length,mark=sep.length+ls.length;
  const ray=(j,s,len)=>Array.from({length:len},(_,k)=>word[(j+s*(k+1)+n*2)%n]).join('');
  const [a,b]=outer(ray(mark,-1,205)),[c,d]=outer(ray(mark,1,205));
  const lo=twoSided(a,c),hi=twoSided(b,d);
  const bidx=BigInt(idx);assert(bidx>=0n&&bidx<8n&&!seen.has(idx));seen.add(idx);
  const bin=j=>plus(min,mul(sub(max,min),j,8n));
  assert(order(bin(bidx),lo)<0n&&order(hi,bin(bidx+1n))<0n);
  for(let j=0;j<n;++j)if(j!==mark){
   const k=BigInt(word[j]);
   const [,u]=outer(ray(j,-1,31)),[,v]=outer(ray(j,1,31));const up=plus([k,1n],plus(u,v));
   assert(order(up,lo)<0n, 'a competing periodic shift');++comparisons;
  }
  if(idx==='0')example.push({gap:i,marked_index:mark,period:word,peak_lower:lo.join('/'),peak_upper:hi.join('/')});
  ++points;
 }
}
console.log(JSON.stringify({exact_periodic_maxima:points,unmarked_shift_comparisons:comparisons,restricted_gap_bands:all.length,example},null,2));
