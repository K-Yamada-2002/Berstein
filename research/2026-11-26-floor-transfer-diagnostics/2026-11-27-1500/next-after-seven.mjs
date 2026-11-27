console.log(JSON.stringify((function(){

const Fs=[
 ["short",["313","1213121","31223","32213"]],
 ["long",["313","1213121","312131223","322131213"]],
];
const J=[[5n,19n],[19n,24n]],cmp=([a,b],[c,d])=>a*d-c*b,add=([a,b],[c,d])=>[a*d+b*c,b*d];
const fold=(w,z)=>[...w].reduceRight(([n,m],d)=>[m,BigInt(d)*m+n],z),rev=w=>[...w].reverse().join("");
return Fs.map(([label,F])=>{
 const good=w=>!F.some(b=>w.includes(b)),R=[...new Set(F.flatMap(w=>Array.from({length:w.length},(_,i)=>w.slice(0,i))))].sort((a,b)=>b.length-a.length),ctx=w=>R.find(p=>w.endsWith(p));
 const depth=Math.max(...F.map(w=>w.length)),M=new Map();
 function greedy(w){
  let s=ctx("3"+w),j=w.length%2,out="",seen=new Map();
  while(!seen.has(s+"|"+j)){
   seen.set(s+"|"+j,out.length);
   const d=[...(j?"321":"123")].find(d=>good(s+d));
   out+=d;s=ctx(s+d);j^=1;
  }
  const k=seen.get(s+"|"+j);return [w+out.slice(0,k),out.slice(k)];
 }
 function bracket(w){
  if(M.has(w))return M.get(w);
  const [a,b]=greedy(w);
  const l=(a+b.repeat(180)).slice(0,100);
  const z=J.map(t=>fold(l,t)).sort((a,b)=>cmp(a,b)<0n?-1:1);M.set(w,z);return z;
 }
 function h(a,b){const x=bracket(a),y=bracket(b);return x.map((v,i)=>add([3n,1n],add(v,y[i])));}
 let n=0,low=[0n,1n],big=[0n,1n],win=[];const todo=[['','']];
 while(todo.length){
  const [a,b]=todo.pop();n++;const [l,r]=h(a,b);
  if(cmp(r,low)<0n)continue;
  if(Math.min(a.length,b.length)===depth){
   if(cmp(l,low)>0n){low=l;win=[[a,b]];}
   else if(cmp(r,low)>=0n)win.push([a,b]);
   if(cmp(r,big)>0n)big=r;
   continue;
  }
  const ns=[..."123"].map(d=>a.length<=b.length?[a+d,b]:[a,b+d]).filter(([a,b])=>good(rev(a)+"3"+b));
  ns.sort(([a,b],[c,d])=>cmp(h(a,b)[1],h(c,d)[1])<0n?-1:1);todo.push(...ns);
 }
 const Q=10n**18n;
 return {label,n,lo:(low[0]*Q/low[1]).toString(),hi:((big[0]*Q+big[1]-1n)/big[1]).toString(),tails:win.slice(0,4).map(([a,b])=>[greedy(a),greedy(b)])};
});
})(),null,2));
