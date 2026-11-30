import assert from 'node:assert/strict';
const S='123',D=2n**52n;
for(const bans of [[],['313'],['131'],['1313','21312','3131','31113']]){
 const ok=w=>bans.every(b=>!w.includes(b));
 const keys=[...new Set(['',...bans.flatMap(s=>Array.from({length:s.length},(_,i)=>s.slice(0,i)))])].filter(ok).sort((a,b)=>b.length-a.length);
 const k=w=>keys.find(c=>w.endsWith(c));
 const step=(c,x)=>ok(c+x)?k(c+x):null;
 let live=new Set(keys);
 for(;;){
  const next=new Set([...live].filter(s=>[...S].some(d=>live.has(step(s,d)))));
  if(next.size===live.size)break;
  live=next;
 }
 const h=k('3333333');
 assert(step(h,'3')===h&&live.has(step(h,'2')));
 const routes=[];
 for(const c of live){
  const nodes=[[c,'']];const vis=new Set([c]);
  for(const [j,w]of nodes){
   if(j===h){routes.push([c,w]);break;}
   for(const d of S){
    const v=step(j,d);
    if(live.has(v)&&!vis.has(v)){vis.add(v);nodes.push([v,w+d]);}
   }
  }
 }
 assert(routes.length===live.size);
 // At every allowed digit suffix the dyadic tail bounds are outward.
 const floor=(n,d)=>n/d,ceil=(n,d)=>(n+d-1n)/d;
 function box(s){let a=D/4n,b=ceil(4n*D,5n);for(const c of [...s].reverse()){const d=BigInt(c);[a,b]=[floor(D*D,d*D+b),ceil(D*D,d*D+a)];}return [a,b];}
 function ex(c,maximum){
  let q='';
  for(let i=0;i<64;i++){
   const d=[...(maximum?S:[...S].reverse().join(''))].find(x=>live.has(step(c,x)));
   assert(d); q+=d;c=step(c,d);maximum=!maximum;
  }
  return q;
 }
 const pa='3'+ex(h,true),pb='3'+ex(h,false),pc='2'+ex(step(h,'2'),true);
 const A=box(pa)[0],B=box(pb)[1],C=box(pc)[0];
 assert(A<B&&B<C);
 const n=(B-A)*(3n*D+C),p=(C-B)*(3n*D+A);
 assert(100n*n<85n*p);
 console.log(JSON.stringify({bans,loop:h,routes,extreme_prefixes:[pa,pb,pc],D:String(D),A:String(A),B:String(B),C:String(C),bound:[n,p].map(String),approx:Number(n)/Number(p),uniform_upper:'85/100'}))
}
