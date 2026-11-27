console.log(JSON.stringify((function(){

const B=["313","1213121"],R=[...new Set(B.flatMap(w=>Array.from({length:w.length},(_,k)=>w.slice(0,k))))].sort((a,b)=>b.length-a.length),D="123";
const good=w=>!B.some(f=>w.includes(f)),ctx=w=>R.find(f=>w.endsWith(f)),rev=w=>[...w].reverse().join("");
const J=[[5n,19n],[19n,24n]],cmp=([a,b],[c,d])=>a*d-b*c,add=([a,b],[c,d])=>[a*d+b*c,b*d];
const fold=(w,z)=>[...w].reduceRight(([n,m],d)=>[m,BigInt(d)*m+n],z);
const matrix=w=>[...w].reduce(([a,b,c,d],e)=>[b,a+b*BigInt(e),d,c+d*BigInt(e)],[1n,0n,0n,1n]);
function greedy(w){
 let u=ctx("3"+w),p=w.length%2,s="",seen=new Map();
 while(!seen.has([u,p].join("|"))){
  seen.set([u,p].join("|"),s.length);
  const order=p?"321":"123",d=[...order].find(z=>good(u+z));
  if(!d)throw Error("dead state");
  s+=d;u=ctx(u+d);p^=1;
 }
 const n=seen.get([u,p].join("|"));
 return [w+s.slice(0,n),s.slice(n)];
}
const A="12131223",C="12231213",S=10n**18n,x=519996153831919234588n;
const L=[4445369888n,10n**9n],H=[4445369889n,10n**9n];
let lo=0n,hi=1000n*S;
while(hi-lo>1n){const mid=(lo+hi)>>1n;if(mid*mid<=270396n*S*S)lo=mid;else hi=mid;}
const ex=([sm,n])=>[sm-n*S,S];
const h=y=>add([3n,1n],add([y-336n*S,250n*S],[y-354n*S,234n*S]));
if(!(cmp(L,h(lo))<0n&&cmp(h(hi),H)<0n))throw Error("radical enclosure");
for(const [word,lin,div] of [[A,336n,250n],[C,354n,234n]]){
 const [a,b,c,d]=matrix(word);
 if(d-a!==lin||2n*c!==div||lin**2n+4n*b*c!==270396n)throw Error("period fields");
}
if(!good(rev(A.repeat(4))+"3"+C.repeat(4)))throw Error("attainment");
const todo=[["",""]],live=[];let n=0;
function up(w){const[p,c]=greedy(w),x=(p+c.repeat(45)).slice(0,70);return J.map(t=>fold(x,t)).sort((a,b)=>cmp(a,b)<0n?-1:1)[1];}
while(todo.length){
 const [a,b]=todo.pop();++n;if(!good(rev(a)+"3"+b)||cmp(add([3n,1n],add(up(a),up(b))),L)<0n)continue;
 if(a.length===6&&b.length===6){live.push([a,b]);continue;}
 for(const d of D)todo.push(a.length<=b.length?[a+d,b]:[a,b+d]);
}
if(JSON.stringify(live.sort())!==JSON.stringify([["121312","122312"],["122312","121312"]]))throw Error("collars");
for(const [a,b] of live){
 const w=[a,b].map(p=>{const[x,y]=greedy(p);return (x+y.repeat(20)).slice(0,80);});
 if(JSON.stringify(w.sort())!==JSON.stringify([A.repeat(10),C.repeat(10)].sort()))throw Error("max pattern");
}
return {tests:n,lower:"4.445369888",upper:"4.445369889",periods:[A,C],formula:"3 + (sqrt(270396)-336)/250 + (sqrt(270396)-354)/234"};

})(),null,2));
