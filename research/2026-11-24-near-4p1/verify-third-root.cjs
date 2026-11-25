'use strict';
const A="12123121231211", B="2123313312111";
const W8=["131","2313","3132","323","23121","12132","22312","21322"];
const W9=W8.filter(x=>x!=="323").concat("21323","32312");
const W10=W8.concat("23122","22132");
const J=[[2637n,10000n],[7914n,10000n]];
const rev=w=>[...w].reverse().join("");
const cmp=([a,b],[c,d])=>a*d-b*c;
const add=([a,b],[c,d])=>[a*d+c*b,b*d];
const cf=(w,x)=>[...w].reduceRight(([a,b],d)=>[b,a+BigInt(d)*b],x);
const interval=(w,term)=>{const x=term.map(t=>cf(w,t));return w.length%2?x.reverse():x};
const height=(a,b)=>add([3n,1n],add(a,b));
const H=(w,i,term,j)=>height(interval(rev(w.slice(0,i)),term)[j],interval(w.slice(i+1),term)[j]);
const assert=(v,msg)=>{if(!v)throw Error(msg)};
const legal=(w,ban)=>ban.every(x=>!w.includes(x));
const words=n=>n?words(n-1).flatMap(w=>Array.from("123",k=>w+k)):[""];
for(const d of "123")for(const x of J){
 const y=cf(d,x);
 assert(cmp(y,J[0])>=0n&&cmp(y,J[1])<=0n,"tail hull");
}
const arms=words(5).map(w=>[w,interval(w,J)[1]]);
for(const bans of [W8,W9]){
 let top=[0n,1n], count=0;
 for(const [x,l] of arms)for(const [y,r] of arms){
  if(!legal(rev(x)+"3"+y,bans))continue;
  count++;const h=height(l,r);if(cmp(h,top)>0n)top=h;
 }
 assert(cmp(top,[4099553n,1000000n])<0n,"bulk bound");
 assert(legal(A.slice(-5),bans)&&legal(B.slice(-5),bans),"last five");
 assert(bans.every(x=>bans.includes(rev(x))),"reflection");
 const ctx=[...new Set(["",...bans.flatMap(w=>Array.from(w,(_,i)=>w.slice(0,i)))])].sort((a,b)=>b.length-a.length);
 const ctxOf=w=>ctx.find(s=>w.endsWith(s));
 assert(ctxOf("22222")==="22"&&legal("22222",bans),"2 cycle");
 for(const x of ctx){
  assert(words(0).concat(words(1),words(2),words(3)).some(c=>legal(x+c+"22222",bans)&&ctxOf(x+c)==="22"),"bridge");
 }
 console.log(JSON.stringify({bans,count,contexts:ctx.length,upper:(Number(top[0])/Number(top[1])).toFixed(16)}));
}
const C=rev(A)+"3"+B;
for(let i=0;i<C.length;i++)if(i!==A.length&&C[i]==="3")
 assert(cmp(H(C,i,J,1),[4094951n,1000000n])<0n,"fixed peak");
const D=10n**38n,N=41421356237309504880168872420969807856n;
assert((N+D)**2n<2n*D**2n&&(N+D+1n)**2n>2n*D**2n,"sqrt2");
const SQ=[[N,D],[N+1n,D]];
const tests=[
 [W8,W10,"12123121231211221231","21233133121111133133",
  [41000000001977978219n,41000000001977994832n],10n**19n],
 [W9,W8,"1212312123121121213311323","212331331211112211233133",
  [40999999998206449861568n,409999999982064522012914n],null]
];
for(const [ban,old,a,b,band,scale] of tests){
 assert(a.startsWith(A)&&b.startsWith(B),"fixed prefixes");
 const u=a.slice(A.length-4)+"22222",v=b.slice(B.length-4)+"22222";
 assert(legal(u,ban)&&legal(v,ban),"new legality");
 assert(!legal(u,old)||!legal(v,old),"must use relaxed language");
 const word=rev(a)+"3"+b;
 const l=H(word,a.length,SQ,0),h=H(word,a.length,SQ,1);
 const [L,U]=scale===null?[[band[0],10n**22n],[band[1],10n**23n]]:band.map(n=>[n,scale]);
 assert(cmp(L,l)<0n&&cmp(h,U)<0n,"point in former exclusion");
 for(let i=0;i<word.length;i++)if(i!==a.length&&word[i]==="3")
  assert(cmp(H(word,i,SQ,1),l)<0n,"explicit peak");
 const dec=([n,d])=>{const t=String(n*10n**29n/d);return t.slice(0,-29)+"."+t.slice(-29)};
 console.log(JSON.stringify({a,b,value_upper:dec(h),value_lower:dec(l)}));
}
// The fixed dominance uses the eight- and nine-ban local caps just checked;
// a general inclusion in L additionally uses lengthening capped copies.
