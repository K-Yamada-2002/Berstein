/* Independent graph construction and BigInt bounds. Only two directed
   edges require exact periodic tail identification. No C++ closure here. */
import fs from 'node:fs';
import assert from 'node:assert/strict';
const q=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const B=['1313','3131','21312','311131213','312131113','131212131','3121213',
         '13111312121213','31113121212131113121212','1312121213111312121'];
assert.deepEqual(q.bans,B);assert.deepEqual(q.root,['11133','12132']);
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
const short=[1234n,-2n,10n,1677n],long=[-2131n,6n,252590n,1379n];
const I=interval(short),J=interval(long),goal=[3n*D+I[0]+J[0],3n*D+I[1]+J[1]];
assert(437347324n*D<goal[0]*100000000n);
const before=directed(pre),after=directed(post);
const close=E.filter(([u,d,v,marked])=>!marked&&d==='3'&&3n*D+before[vi.get(u)][1]+after[vi.get(v)][1]>=goal[0]);
assert.equal(close.length,2);
const markReach=new Set(E.filter(e=>e[3]).map(e=>e[2]));
for(let change=true;change;){
 change=false;
 for(const [u,,v]of E)if(markReach.has(u)&&!markReach.has(v)){markReach.add(v);change=true;}
}
const rightReach=R.filter(w=>vi.has(tuple('R',w)));
assert(rightReach.every(w=>markReach.has(tuple('R',w))));
assert(close.some(e=>JSON.parse(e[0])[0]==='R'));
// Right-state graph with no mark: every admissible finite path closes
// into a periodic path, and both maximizing rays must be attained for
// alpha itself to be a periodic value.
const rightSet=new Set(rightReach.map(w=>vi.get(tuple('R',w))));
const start=vi.get(tuple('R',rightReach[0]));
for(const graph of [pre,post]){
 const reached=new Set([start]),Q=[start];
 for(const i of Q)for(const [,j] of graph[i])if(rightSet.has(j)&&!reached.has(j)){reached.add(j);Q.push(j);}
 assert.equal(reached.size,rightSet.size);
}


const M=w=>[...w].reduce(([a,b,c,d],x)=>[b,a+b*BigInt(x),d,c+d*BigInt(x)],[1n,0n,0n,1n]);
function certifyTail(G,s,candidate,box){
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
   const [u,v,d,z]=candidate;
   assert.equal(P*(u*u+v*v*d)+Q*u*z+R*z*z,0n);
   assert.equal(2n*P*u*v+Q*v*z,0n);
   assert.notEqual(P,0n);
   const ib=interval(candidate), other=interval([u,-v,d,z]);
   assert(ib[0]<=box[1]&&box[0]<=ib[1]);
   assert(other[1]<box[0]||other[0]>box[1]);
   return [a,b];
  }
  seen.set(key,w.length); assert(seen.size<100000);
  for(const d of p?[...A].reverse():A){
   const z=[...new Set(U.flatMap(v=>G[v].filter(([a])=>a===d).map(([,j])=>j)))].sort((x,y)=>x-y);
   if(z.length){U=z;p^=1;w+=d;break;}
  }
 }
}
const modes=[];
for(const [u,d,v]of close){
 const x=before[vi.get(u)],y=after[vi.get(v)];
 const left=(x[0]<=I[1]&&I[0]<=x[1])?short:long;
 const right=left===short?long:short;
 const l=certifyTail(pre,u,left,x),r=certifyTail(post,v,right,y);
 modes.push([JSON.parse(u),JSON.parse(v),l,r]);
}
const periods=modes.filter(m=>m[0][0]==='R').map(m=>m.slice(2).map(([,w])=>{
 const p=Array.from({length:w.length},(_,i)=>i+1).find(k=>w.length%k===0&&w.slice(0,k).repeat(w.length/k)===w);
 return p;
}));
assert(periods.length===1&&periods[0][0]!==periods[0][1]);
const fmt=x=>`${x/D}.${(x%D).toString().padStart(66,'0')}`;
console.log(JSON.stringify({passed:true,states:V.length,right_states_reachable_from_mark:rightReach.length,right_pure_strongly_connected:true,right_maximal_tail_periods:periods[0],center_cases:E.filter(x=>!x[3]&&x[1]==='3').length,cap_bracket:goal.map(fmt),critical:modes,
  cap:'3 + (1234-2*sqrt(10))/1677 + (-2131+6*sqrt(252590))/1379'}));
