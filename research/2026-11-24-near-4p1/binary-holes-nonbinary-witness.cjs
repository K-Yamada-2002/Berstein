
const pairs=[["12221","22112"],["1221122","2212211"],["122111112","221211111"],["122111212","221212111"]].map(([p,q])=>["12"+p,"21"+q]);
const U=10n**18n;
const J=[[1n,3n],[3n,4n]],I=[1n,0n,0n,1n];
function app([a,b,c,d],k){return [b,a+k*b,d,c+k*d]}
function project([a,b,c,d],[n,q]){return [a*n+b*q,c*n+d*q]}
function get(m){
 let [x,y]=J.map(r=>project(m,r)).sort(([a,b],[c,d])=>a*d-c*b<0n?-1:1);
 return {m,l:x[0]*U/x[1],h:(y[0]*U+y[1]-1n)/y[1],k:null};
}
function root(w){return get([...w].reduce((m,k)=>app(m,BigInt(k)),I))}
function kids(s){return s.k??=[get(app(s.m,1n)),get(app(s.m,2n))]}
const origin=41n*U/10n;
const start=origin,end=origin+U/10000000n; // positive 10^-7
const expected=[
["4100000039359610594","4100000039549437135"],
["4100000002760903748","4100000002774201507"],
["4100000000917016811","4100000000921432675"],
["4100000000452430612","4100000000454609097"]
];

const cases=expected.concat([["4100000003942200000","4100000003942910000"]]);
function audit(target,depth){
 const [L,H]=target.map(BigInt), hits=[],counts=[], inside=[];
 const append=(s,k)=>{let t=get(app(s.m,k));return {...t,w:s.w+k};};
 const lift=(s,w)=>({...s,w});
 for(let j=0;j<pairs.length;j++){
  let [l,r]=pairs[j],X=lift(root(l),l),Y=lift(root(r),r);
  let stack=[[X,Y,0,0]],local=0;
  while(stack.length){
    let [a,b,p,q]=stack.pop(),mn=3n*U+a.l+b.l,mx=3n*U+a.h+b.h;
    if(mx<L||mn>H)continue;
    local++;
    if(L<=mn&&mx<=H&&inside.length===0)inside.push([j,a.w,b.w,String(mn),String(mx)]);
    if(p===depth&&q===depth){hits.push([mn<L?L:mn,mx>H?H:mx]);continue}
    if(q===depth||(p<depth&&a.h-a.l>=b.h-b.l)) for(let k of [1n,2n])stack.push([append(a,k),b,p+1,q]);
    else for(let k of [1n,2n])stack.push([a,append(b,k),p,q+1]);
    if(local>220000)throw Error("budget");
  }
  counts.push(local);
 }
 hits.sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);
 let cursor=L,gaps=[];
 for(let [a,b] of hits){if(a-cursor>=2n)gaps.push([cursor===L?L:cursor+1n,a-1n]);if(b>cursor)cursor=b;}
 if(H-cursor>=1n)gaps.push([cursor===L?L:cursor+1n,H]);
 return {counts,n:hits.length,inside,ng:gaps.length,gaps:gaps.sort((a,b)=>a[1]-a[0]>b[1]-b[0]?-1:1).slice(0,10).map(x=>x.map(String))};
}

const certified=[
 [0,["4100000039451074900","4100000039451147224"],13],
 [1,["4100000002763823805","4100000002763830083"],15],
 [4,cases[4],15]
];
for(const [i,t,d] of certified){
 const a=audit(t,d);if(a.n!==0)throw Error("gap nonempty");
 console.log(JSON.stringify({i,t,d,counts:a.counts}));
}

const V=[[1n,4n],[4n,5n]];
function gm(w){let m=w.split("").reduce((p,k)=>app(p,BigInt(k)),I);
let [x,y]=V.map(r=>project(m,r)).sort(([a,b],[c,d])=>a*d-c*b<0n?-1:1);return [x[0]*U/x[1],(y[0]*U+y[1]-1n)/y[1]]}
const ht=(a,b)=>3n*U+a+b;
const rv=s=>[...s].reverse().join("");
function auditPoint(l,r,L,H){
 let x=gm(l+"2".repeat(18)),y=gm(r+"2".repeat(18)), lo=ht(x[0],y[0]),hi=ht(x[1],y[1]);
 if(lo<=L||hi>=H)return;
 const W=rv(l)+"3"+r;let max=0n;
 for(let i=0;i<W.length;i++)if(i!==l.length&&W[i]==="3"){let v=ht(gm(rv(W.slice(0,i))+"2".repeat(18))[1],gm(W.slice(i+1)+"2".repeat(18))[1]);if(v>max)max=v;}
 if(max>=lo)return;
 // Each 3 in the long finite periodic repetition has both full sides of padding.
 const m=20,z=W+"2".repeat(2*m),d=z.length,ZZ=z.repeat(3);let pm=0n;
 for(let i=d;i<2*d;i++)if(i!==d+l.length&&ZZ[i]==="3"){let v=ht(gm(rv(ZZ.slice(i-m,i)))[1],gm(ZZ.slice(i+1,i+m+1))[1]);if(v>pm)pm=v;}
 if(pm>=lo)return;
 return {l,r,interval:[String(lo),String(hi)],caps:[String(max),String(pm)]};
}

let frontier=[["",""]];
for(let i=1;i<=11;i++){
 const next=[];
 for(const [p,q] of frontier) for(const a of "12")for(const b of "12"){
   const x=p+a,y=q+b;if(x>y)continue;
   const X=root(x),Y=root(y);
   if(ht(X.h,Y.h)>=start&&ht(X.l,Y.l)<=end)next.push([x,y]);
 }frontier=next;
}
if(frontier.length!==8||frontier.some(([p,q])=>!pairs.some(([x,y])=>p.startsWith(x)&&q.startsWith(y))))throw Error("not exhausted");
console.log({binaryDepth11:frontier.length,roots:pairs});
const witnesses=[
 ["1212223112121132111212","212211111121132121121113",0],
 ["1212223112111221211112111","2122111111211331112212111",1],
 ["12122231121112311122","212211111121132122211",2]
];
for(const [l,r,i] of witnesses){
 const target=certified[i][1].map(BigInt), p=auditPoint(l,r,...target);
 if(!p)throw Error("nonbinary insertion witness "+i);
 console.log({target:target.map(String),...p});
}
// For the point use constant 2 tails. For L, repeat rev(l)·3·r with
// a separator of 2^n, n>=40. Every noncentral 3 has a fixed radius-20
// window independent of n; all other digits have height at most 18/5.
// The marked phase tends to the exact all-2-tail value. Only the
// graph-free exact-one-3 slice is exhausted by the binary search.

