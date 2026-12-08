/* Independent graph construction and BigInt bounds. Only two directed
   edges require exact periodic tail identification. No C++ closure here. */
import fs from 'node:fs';
import assert from 'node:assert/strict';
const q=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const B=q.bans;
assert(B.length>0 && B.every(w=>/^[123]+$/.test(w)) && q.root.length===2 && q.root.every(w=>/^[123]+$/.test(w)));
const A=['1','2','3'], rev=w=>[...w].reverse().join('');
const leftRoot=rev(q.root[0]),rightRoot=q.root[1],leftB=B.map(rev);
const tuple=(a,b)=>JSON.stringify([a,b]);
function build(bs,extra){
 const allowed=s=>bs.every(x=>!s.includes(x));
 const P=new Set(['', ...bs.flatMap(x=>[...x].map((_,i)=>x.slice(0,i))), ...extra]);
 const T=[...P].filter(allowed).sort((x,y)=>y.length-x.length||x.localeCompare(y));
 return [T, w=>T.find(x=>w.endsWith(x)),allowed];
}
const edges=[];
const [L,ls,legalL]=build(leftB,Array.from({length:leftRoot.length+1},(_,k)=>leftRoot.slice(0,k)));
const [R,rs,legalR]=build(B,[]);
for(const [tag,states,step,legal] of [['L',L,ls,legalL],['R',R,rs,legalR]]){
 for(const w of states) for(const a of A) if(legal(w+a))
  edges.push([tuple(tag,w),a,tuple(tag,step(w+a)),false]);
}
for(const w of L)if(w.endsWith(leftRoot))edges.push([tuple('L',w),'3',tuple('F',0),true]);
assert(legalR(rightRoot));
Array.from(rightRoot).forEach((d,i)=>edges.push([tuple('F',i),d,
 i+1===rightRoot.length?tuple('R',rs(rightRoot)):tuple('F',i+1),false]));
let E=edges;
for(;;){
 const pre=new Set(E.map(x=>x[0])),post=new Set(E.map(x=>x[2]));
 const e=E.filter(([x,,y])=>post.has(x)&&pre.has(y));
 if(e.length===E.length)break;E=e;
}
const asKey=([u,d,v,t])=>JSON.stringify([JSON.parse(u),d,JSON.parse(v),t]);
assert.deepEqual(E.map(asKey).sort(),q.edges.map(e=>JSON.stringify(e)).sort());
const V=[...new Set(E.map(x=>x[0]))].sort(), vi=new Map(V.map((x,i)=>[x,i]));
const pre=V.map(()=>[]),post=V.map(()=>[]);
for(const [u,d,v] of E){pre[vi.get(v)].push([d,vi.get(u)]);post[vi.get(u)].push([d,vi.get(v)]);}
const D=10n**66n, D2=D*D, min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
const dl=(d,r)=> D2/(BigInt(d)*D+r);
const up=(d,r)=> {const t=BigInt(d)*D+r;return (D2+t-1n)/t;};
function directed(G){
 let X=V.map(()=>[D/4n,4n*D/5n]),Y=X.map(a=>[...a]);
 for(let i=0;i<108;++i){
  const x=[],y=[];
  for(const g of G){
   assert(g.length);
   x.push([g.map(([d,k])=>dl(d,Y[k][1])).reduce(min),g.map(([d,k])=>up(d,Y[k][0])).reduce(min)]);
   y.push([g.map(([d,k])=>dl(d,X[k][1])).reduce(max),g.map(([d,k])=>up(d,X[k][0])).reduce(max)]);
  }
  X=x;Y=y;
 }
 return Y;
}
function sqrt(n){
 let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 for(;;){const b=(a+n/a)/2n;if(b>=a)return a;a=b;}
}
const flo=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
const interval=([a,b,d,c])=>{
 const z=sqrt(d*D2);assert(z*z<=d*D2&&(z+1n)*(z+1n)>d*D2);
 return [flo(a*D+b*(b>=0n?z:z+1n),c),-flo(-a*D-b*(b>=0n?z+1n:z),c)];
};
const before=directed(pre),after=directed(post);
const centers=E.filter(([,d,,mark])=>d==='3'&&!mark).map(([u,d,v])=>({u,v,
 lo:3n*D+before[vi.get(u)][0]+after[vi.get(v)][0],
 hi:3n*D+before[vi.get(u)][1]+after[vi.get(v)][1]}));
const floor=centers.map(x=>x.lo).reduce(max);
const close=centers.filter(x=>x.hi>=floor);
const M=w=>[...w].reduce(([a,b,c,d],x)=>[b,a+b*BigInt(x),d,c+d*BigInt(x)],[1n,0n,0n,1n]);
function exactTail(G,s,box){
 // Independently derive the eventually repeating maximal digit sequence.
 let U=[vi.get(s)],p=0,w='';const seen=new Map();
 for(;;){
  const key=p+':'+U.join(',');
  if(seen.has(key)){
   const k=seen.get(key),a=w.slice(0,k),b=w.slice(k);
   const [m,n,o,p0]=M(b), [h,j,l,r]=M(a);
   // The periodic equation is o*x^2 + (p0-m)*x - n=0;
   // substitution x=(r*t-j)/(h-l*t) yields these coefficients for t.
   const P=o*r*r-(p0-m)*r*l-n*l*l;
   const Q=-2n*o*r*j+(p0-m)*(r*h+j*l)+2n*n*h*l;
   const R=o*j*j-(p0-m)*j*h-n*h*h;
   const sg=P>0n?1n:-1n, d=Q*Q-4n*P*R, z=2n*P*sg;
   assert(d>0n && z>0n);
   const roots=[[-sg*Q,1n,d,z],[-sg*Q,-1n,d,z]];
   const selected=roots.filter(r=>{const h=interval(r);return h[0]<=box[1]&&box[0]<=h[1];});
   assert.equal(selected.length,1,'tail roots not separated');
   return {ray:[a,b],surd:selected[0]};

  }
  seen.set(key,w.length); assert(seen.size<100000);
  for(const d of p?[...A].reverse():A){
   const z=[...new Set(U.flatMap(v=>G[v].filter(([a])=>a===d).map(([,j])=>j)))].sort((x,y)=>x-y);
   if(z.length){U=z;p^=1;w+=d;break;}
  }
 }
}
const modes=close.map(({u,v,lo,hi})=>({
  edge:[JSON.parse(u),JSON.parse(v)], lo,hi,
  left:exactTail(pre,u,before[vi.get(u)]),right:exactTail(post,v,after[vi.get(v)])}));
function equal(A,B){
 let rationalN=0n,rationalD=1n;
 const terms=new Map();
 for(const [z,sg]of [[A.left.surd,1n],[A.right.surd,1n],[B.left.surd,-1n],[B.right.surd,-1n]]){
  const [a,b,d,c]=z;
  rationalN=rationalN*c+sg*a*rationalD;rationalD*=c;
  const n=sqrt(d);
  if(n*n===d){rationalN=rationalN*c+sg*b*n*rationalD;rationalD*=c;continue;}
  let done=false;
  for(const [D,[v,w]]of terms){
   const r=sqrt(d*D);
   if(r*r===d*D){terms.set(D,[v*D*c+sg*b*r*w,w*D*c]);done=true;break;}
  }
  if(!done)terms.set(d,[sg*b,c]);
 }
 return rationalN===0n && [...terms.values()].every(([v])=>v===0n);
}
assert(modes.every(z=>equal(z,modes[0])),'competing edge extrema are not proved exactly equal');
let exact_range=[3n*D,3n*D];
for(const s of [modes[0].left.surd,modes[0].right.surd]){
 const h=interval(s);exact_range=exact_range.map((x,i)=>x+h[i]);
}
assert(centers.filter(z=>z.hi<floor).every(z=>z.hi<exact_range[0]));
const rset=new Set(R.filter(x=>vi.has(tuple('R',x))).map(x=>vi.get(tuple('R',x))));
const sr=[...rset][0];
const rightStrong=rset.size>0&&[pre,post].every(G=>{
 const U=new Set([sr]),Q=[sr];
 for(const i of Q)for(const [,j] of G[i])if(rset.has(j)&&!U.has(j)){U.add(j);Q.push(j);}
 return U.size===rset.size;
});
const period=([,w])=>Array.from({length:w.length},(_,i)=>i+1).find(k=>w.length%k===0&&w.slice(0,k).repeat(w.length/k)===w);
const rightPeriods=modes.filter(x=>x.edge.every(s=>s[0]==='R')).map(x=>[period(x.left.ray),period(x.right.ray)]);
const periodicStrictLeft=rightStrong&&rightPeriods.length>0&&rightPeriods.every(([a,b])=>a!==b);
const fmt=x=>`${x/D}.${(x%D).toString().padStart(66,'0')}`;
console.log(JSON.stringify({passed:true,states:V.length,center_cases:centers.length,right_strongly_connected:rightStrong,right_maximal_periods:rightPeriods,pure_arm_periodic_strict_left:periodicStrictLeft,exact_range:exact_range.map(fmt),
 critical:modes.map(({edge,left,right})=>({edge,left:{ray:left.ray,surd:left.surd.map(String)},right:{ray:right.ray,surd:right.surd.map(String)}}))}));
