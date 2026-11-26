import assert from 'node:assert/strict';
const Q=[[2637n,10000n],[3957n,5000n]];
const sum=([a,b],[c,d])=>[a*d+b*c,b*d];
const sub=([a,b],[c,d])=>[a*d-b*c,b*d];
const cmp=([a,b],[c,d])=>a*d-b*c;
const tail=(w,t)=>[...w].reduceRight(([a,b],v)=>[b,a+BigInt(v)*b],t);
const memo=new Map();
const I=w=>{
 if(!memo.has(w))memo.set(w,Q.map(x=>tail(w,x)).sort((a,b)=>cmp(a,b)<0n?-1:1));
 return memo.get(w);
};
const ok=w=>!w.includes('13')&&!w.includes('31');
for(const [n,k] of [[4,5],[6,5],[8,8],[10,10],[12,11],[16,14],[20,17],[24,20]]){
 let D=10n**BigInt(k);
 let lo=sub([11n,10n],[1n,D]),hi=sum([11n,10n],[1n,D]);
 let visited=0,terminal=0,max=0;
 const walk=(a,b)=>{
  visited++;max=Math.max(max,a.length+b.length);
  const u=I(a),v=I(b);
  if(cmp(sum(u[0],v[0]),hi)>0||cmp(sum(u[1],v[1]),lo)<0)return;
  if(Math.min(a.length,b.length)>=n&&!a.slice(0,n).includes('3')&&!b.slice(0,n).includes('3')){
    terminal++;return;
  }
  assert(a.length+b.length<110 && visited<600000,'unresolved branch');
  const left=cmp(sub(u[1],u[0]),sub(v[1],v[0]))>=0n;
  for(const d of '123'){
    let x=left?a+d:a,y=left?b:b+d;
    if(ok(x)&&ok(y))walk(x,y);
  }
 };
 walk('','');
 console.log(n,k,{visited,terminal,max});
}
