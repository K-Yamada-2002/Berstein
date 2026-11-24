const make = (function make(bad) {
const A="123", S=100000000000000n, B0=[1n,4n], B1=[4n,5n];
const m0=[1n,0n,0n,1n];
const nextMat=([a,b,c,d],v)=>[b,a+v*b,d,c+v*d];
const mat=w=>[...w].reduce((m,d)=>nextMat(m,BigInt(d)),m0);
const apply=([a,b,c,d],[n,q])=>[a*n+b*q,c*n+d*q];
const lt=([a,b],[c,d])=>a*d<b*c;
const sort=xs=>xs.sort((x,y)=>lt(x,y)?-1:lt(y,x)?1:0);
const box=m=>sort([apply(m,B0),apply(m,B1)]);
const add=([a,b],[c,d])=>[a*d+b*c,b*d];
const grid=(a,ceil)=>Number((S*a[0]+(ceil?a[1]-1n:0n))/a[1]);
const legal=(w)=>bad.every(f=>!w.includes(f));
const states=[...new Set(["",...bad.flatMap(w=>[...w].map((_,i)=>w.slice(0,i)))])].sort((a,b)=>b.length-a.length||a.localeCompare(b));
const id=w=>states.findIndex(s=>w.endsWith(s));
const next=states.map(s=>[...A].map(d=>legal(s+d)?id(s+d):-1));
let live=next.map(()=>true), old;
do {old=live;live=next.map(row=>row.some(j=>j>=0&&old[j]));}while(live.some((b,i)=>b!==old[i]));
const cycle=(state,least)=>{
 let w="", p=0, seen=new Map;
 while(!seen.has(state+":"+p)){
   seen.set(state+":"+p,w.length);
   const row=next[state];
   const j=least===(p===0)?row.findLastIndex(x=>x>=0&&live[x]):row.findIndex(x=>x>=0&&live[x]);
   if(j<0)throw Error("dead state");
   state=row[j];p^=1;w+=A[j];
 }
 const i=seen.get(state+":"+p);
 return [w.slice(0,i),w.slice(i)];
};
const limits=states.map((_,i)=>!live[i]?null:[true,false].map(min=>{
 const [p,c]=cycle(i,min),w=(p+c.repeat(60)).slice(0,56);
 return box(mat(w))[min?0:1];
}));
const iv=(m,i,p)=>{
 const [lo,hi]=p?limits[i].slice().reverse():limits[i];
 return [grid(apply(m,lo),false),grid(apply(m,hi),true)];
}
const node=w=>{
 const m=mat(w),i=id(w);
 if(!live[i])throw Error("bad initial state");
 return {w,m,i,d:w.length,h:iv(m,i,w.length%2)};
};
const kids=a=>a.k??=next[a.i].flatMap((j,k)=>{
 if(j<0||!live[j])return [];
 const m=nextMat(a.m,BigInt(A[k]));
 const d=a.d+1;
 return [{w:a.w+A[k],m,i:j,d,h:iv(m,j,d%2)}];
});
const outer=(a,b,lo,hi,depth,cap)=>{
 const initial=[node(a),node(b)], base=3*Number(S);
 const sideDepths=initial.map(p=>p.d+depth);
 const q=[initial],hits=[];
 let n=0,uncapped=true,levels={};
 // Breadth-first so a frontier budget is distributed over both sides.
 for(let k=0;k<q.length;k++){
  const [x,y]=q[k];
  const l=Math.max(lo,base+x.h[0]+y.h[0]),h=Math.min(hi,base+x.h[1]+y.h[1]);
  if(l>h)continue;
  n++;
  if(n>=cap || (x.d>=sideDepths[0]&&y.d>=sideDepths[1])){
    uncapped&&=n<cap;hits.push([l,h]);continue;
  }
  if(x.d<sideDepths[0]&&(y.d>=sideDepths[1]||x.h[1]-x.h[0]>=y.h[1]-y.h[0]))
    for(const z of kids(x))q.push([z,y]);
  else for(const z of kids(y))q.push([x,z]);
 }
 return {n,uncapped,hits};
};
const union=(hits,lo,hi)=>{
 const cs=[],holes=[];
 for(const [a,b] of hits.sort((x,y)=>x[0]-y[0]||x[1]-y[1])){
   if(cs.length&&a<=cs.at(-1)[1])cs.at(-1)[1]=Math.max(b,cs.at(-1)[1]);
   else cs.push([a,b]);
 }
 let x=lo;
 for(const [a,b] of cs){if(a>x)holes.push([x,a]);x=Math.max(x,b);}
 if(x<hi)holes.push([x,hi]);
 return {components:cs.length,holes:holes.length,largest:holes.sort((x,y)=>(y[1]-y[0])-(x[1]-x[0])).slice(0,8)};
};
return {states,cycle,live,iv,node,kids,outer,union,mat,box,grid,sort,add,legal};
});


function finiteTails(root,rules,k){
 const legal=w=>rules.every(f=>!w.includes(f));
 let roots=[root];
 for(let j=0;j<k;j++)roots=roots.flatMap(w=>["1","2","3"].map(c=>w+c)).filter(w=>legal(w.slice(-5)));
 const S=10n**60n;let a=0n,b=2n*S;
 while(b-a>1n){const d=(a+b)/2n;if(d*d<=2n*S*S)a=d;else b=d;}
 const g=10n**14n, data=[];
 function val(w,q){let d=S;for(const c of [...w].reverse())[q,d]=[d,BigInt(c)*d+q];return [q,d];}
 for(const w of roots){
   if(!legal(w.slice(-4)+"22222"))continue;
   const t=[val(w,a-S),val(w,b-S)];
   if(w.length%2)t.reverse();
   const [p,q]=t[0],[r,s]=t[1];
   const l=Number(p*g/q),h=Number((r*g+s-1n)/s);data.push({w,l,h});
 }
 return data.sort((a,b)=>a.l-b.l||a.h-b.h);
}
function walk(rules,k,lo,hi,bin=1,threshold=50){
 const A=finiteTails("1212",rules,k),B=finiteTails("2122",rules,k),base=3e14;
 let trace=new Map, pairs=0;
 function lower(x){
  let l=0,r=B.length;while(l<r){let m=(l+r)>>1;if(B[m].l<x)l=m+1;else r=m;}return l;
 }
 for(const a of A){
  let i=lower(lo-base-a.l-3);
  for(;i<B.length;i++){
   const b=B[i],l=base+a.l+b.l,h=base+a.h+b.h;
   if(l>hi)break;
   if(h<lo)continue;
   const t=Math.floor((l-lo)/bin);
   if(!trace.has(t))trace.set(t,{l,h,w:[a.w,b.w]});
   pairs++;
  }
 }
 let prev={l:lo,h:lo,w:"target left"},max={d:0},large=[];
 for(const n of [...trace.values(),{l:hi,h:hi,w:"target right"}].sort((a,b)=>a.l-b.l)){
  const d=n.h-prev.l;
  if(d>max.d)max={d,left:prev,right:n};
  if(d>threshold)large.push({d,left:prev,right:n});
  prev=n;
 }
 return {k,counts:[A.length,B.length],pairs,retained:trace.size,max,large,points:[...trace.values()]};
}function repair(rules,gaps,threshold=50){
 const G=make(rules), base=300000000000000,F=10n**14n;
 const B=[ [41421356237309504880168872420969807856967187537694n,10n**50n], [41421356237309504880168872420969807856967187537695n,10n**50n]];
 // Check terminal bracket sqrt(2)-1 by squaring endpoints.
 if(!B.every(([n,d],i)=>i?(n+d)**2n>2n*d*d:(n+d)**2n<2n*d*d))throw Error("constant 2 bracket");
 const ids=new Map;
 function actual(x){
   if(ids.has(x.w))return ids.get(x.w);
   let data=null;
   if(G.legal(x.w.slice(-4)+"22222")){
     const [a,b,c,d]=x.m,t=B.map(([n,q])=>[a*n+b*q,c*n+d*q]).sort((p,q)=>p[0]*q[1]<q[0]*p[1]?-1:1);
     data=t.map(([n,d],i)=>Number((n*F+(i?d-1n:0n))/d));
   }
   ids.set(x.w,data);return data;
 }
 // Take exact nodes from the same generator without materializing all trees.
 const GJ=G.kids;
 function pick(lo,hi,cap=8000){
   let nodes=0;
   const s=[[G.node("1212"),G.node("2122")]],middle=(lo+hi)/2;
   while(s.length&&nodes++<cap){
     const [a,b]=s.pop();
     if(a.h[0]+b.h[0]+base>hi||a.h[1]+b.h[1]+base<lo)continue;
     const L=actual(a),R=actual(b);
     if(L&&R&&L[0]+R[0]+base>=lo&&L[1]+R[1]+base<=hi)return {l:L[0]+R[0]+base,h:L[1]+R[1]+base,w:[a.w,b.w]};
     if(a.d>=24&&b.d>=24)continue;
     const both=a.d<24&&(b.d>=24||a.h[1]-a.h[0]>=b.h[1]-b.h[0])?GJ(a).map(x=>[x,b]):GJ(b).map(x=>[a,x]);
     both.sort((x,y)=>Math.abs(y[0].h[0]+y[1].h[0]+base-middle)-Math.abs(x[0].h[0]+x[1].h[0]+base-middle));
     s.push(...both);
   }
   return null;
 }
 const left=[],newPoints=[];
 for(const {left:a,right:b} of gaps){
   const Q=[[a,b]];
   while(Q.length){
     const [a,b]=Q.pop(),d=b.h-a.l;
     if(d<=threshold)continue;
     const width=b.l-a.h,h1=a.h+Math.ceil(width/4),h2=b.l-Math.ceil(width/4),u=pick(h1,h2);
     if(!u){left.push({d,a,b});continue;}
     newPoints.push(u);Q.push([a,u],[u,b]);
   }
 }
 return {saved:newPoints.length,large:left.sort((a,b)=>b.d-a.d),newPoints};
}

const rules=["131","2313","3132","323","23121","12132","23122","22132","22312","21322"];
function certifyBulk(){
 const A="123",I=[[2637n,10000n],[3957n,5000n]],cap=[2049n,500n];
 const lt=([a,b],[c,d])=>a*d<b*c,add=([a,b],[c,d])=>[a*d+b*c,b*d];
 const cf=(w,t)=>[...w].reverse().reduce(([n,d],k)=>[d,BigInt(k)*d+n],t);
 const legal=w=>rules.every(f=>!w.includes(f));
 const upper=w=>{const [a,b]=I.map(t=>cf(w,t));return lt(a,b)?b:a;};
 for(const d of A)for(const c of I){const f=cf(d,c);if(lt(f,I[0])||lt(I[1],f))throw Error("tail invariance");}
 const w=[...A].flatMap(x=>[...A].flatMap(y=>[...A].map(z=>x+y+z)));
 let count=0;
 for(const l of w)for(const r of w){
   if(!legal([...l].reverse().join("")+"3"+r))continue;
   if(!lt(add([3n,1n],add(upper(l),upper(r))),cap))throw Error("bulk");
   count++;
 }
 if(!legal("1212")||!legal("2122")||["1212","2122"].some(x=>x.slice(0,3).includes("3")))throw Error("fixed core");
 return count;
}
const cases=[
 {label:"first 10^-8",args:[13,410000000000000,410000001000000,3,50],expected:[4219,62,71]},
 {label:"right part of the short root band",args:[10,410000000000000,410009551000000,10000,100000],expected:[0,24,26]}
];
const mode=typeof process==="undefined"?null:process.argv[2];
const bulk=certifyBulk();
const result=cases.flatMap((q,i)=>{
 if(mode&&mode!==String(i+1))return [];
 const [k,lo,hi,bin,threshold]=q.args;
 const x=walk(rules,...q.args),r=repair(rules,x.large,threshold);
 if(r.large.length||x.large.length!==q.expected[1]||r.saved!==q.expected[2])throw Error("mesh expectation");
 const S=10n**24n,L=414213562373095048801688n,H=L+1n;
 if((L+S)**2n>=2n*S*S || (H+S)**2n<=2n*S*S)throw Error("independent sqrt");
 const precision=10n**16n;
 const keyCache=new Map();
 function independentTail(word,root){
   if(!word.startsWith(root)||rules.some(f=>(word+"22222").includes(f)))throw Error("independent grammar");
   if(keyCache.has(word))return keyCache.get(word);
   function evalTail(n,d){
     for(let j=word.length-1;j>=0;j--){const k=word.charCodeAt(j)-48;if(k<1||k>3)throw Error("alphabet");[n,d]=[d,n+BigInt(k)*d];}
     return [n,d];
   }
   const a=evalTail(word.length%2?H:L,S),b=evalTail(word.length%2?L:H,S);
   const z=[Number(a[0]*precision/a[1]),Number((b[0]*precision+b[1]-1n)/b[1])];
   keyCache.set(word,z);return z;
 }
 const independent=x.points.concat(r.newPoints).map(({w:[a,b]})=>{
   const A=independentTail(a,"1212"),B=independentTail(b,"2122");
   // Subtract 4.1 before conversion from the exact grid to Number (the final offsets are small).
   return [A[0]+(B[0]-5500000000000000)-5500000000000000,A[1]+(B[1]-5500000000000000)-5500000000000000];
 }).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
 const high=(hi-lo)*100;
 let p=0,max=0;
 for(const [l,h] of independent){max=Math.max(max,h-p);p=l;}
 max=Math.max(max,high-p);
 if(max>threshold*100)throw Error("independent max gap exceeded: "+max);
 return [{label:q.label,target:[lo,hi],bulk,representatives:x.retained,pairs:x.pairs,repairs:r.saved,independentMaxGrid:max,independentScale:1e16}];
});
if(!result.length)throw Error("run both modes, or pass 1 or 2");
console.log(JSON.stringify(result,null,2));
