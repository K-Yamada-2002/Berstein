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
const r=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));
let X=V.map(()=>[D/4n,4n*D/5n]),Y=X.map(p=>[...p]);
function minTubes(G){
 let X=V.map(()=>[D/4n,4n*D/5n]); let Y=X.map(p=>[...p]);
 for(let step=0;step<94;step++){
  const nextMin=G.map(e=>[e.map(([d,k])=>dl(d,Y[k][1])).reduce(min),e.map(([d,k])=>up(d,Y[k][0])).reduce(min)]);
  const nextMax=G.map(e=>[e.map(([d,k])=>dl(d,X[k][1])).reduce(max),e.map(([d,k])=>up(d,X[k][0])).reduce(max)]);
  X=nextMin;Y=nextMax;
 }
 return X;
}
const before=minTubes(pre),after=minTubes(post);
const right=V.map((u,i)=>[JSON.parse(u),i]).filter(([u])=>u[0]==='R').map(([,i])=>i);
const rightSet=new Set(right);
const lift=(digits,x)=>[...digits].reverse().reduce(([l,h],d)=>[dl(d,h),up(d,l)],x)[0];
const [tNumer,tDen]=r.target.split('/').map(BigInt);
const units=tDen||1n;
let cases=0;
for(const w of r.validated){
 const item=r.validation[w];assert(item && w[item.index]==='3');
 let seen=0;
 for(const u of right){
  let v=u;
  for(const d of w){
   const i=post[v].find(([q,j])=>q===d&&rightSet.has(j));
   if(!i){v=-1;break;}
   v=i[1];
  }
  if(v<0)continue;
  const lo=3n*D+lift(rev(w.slice(0,item.index)),before[u])+lift(w.slice(item.index+1),after[v]);
  assert(lo*units>tNumer*D,'nonuniform arm cut');
  seen++;
 }
 assert.equal(seen,item.states); cases+=seen;
}
console.log(JSON.stringify({passed:true,words:r.validated.length,contexts:cases,target:r.target}));
