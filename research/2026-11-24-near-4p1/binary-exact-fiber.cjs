// Exact classification of binary-arm one-3 witnesses at 41/10.
// Run with Node. Certified by integer matrix multiplication and rational CF hulls.
const I=[1n,0n,0n,1n],J=[[1n,3n],[3n,4n]],R=[-10n,11n,0n,10n],T=[7n,-9n,-8n,-4n];
const code=[["12221","22112"],["1221122","2212211"],["122111112","221211111"],["122111212","221212111"]];
const need=(x,msg)=>{if(!x)throw Error(msg)};
function prod([a,b,c,d],[e,f,g,h]){return[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h]}
const adj=([a,b,c,d])=>[d,-b,-c,a];
const digit=k=>[0n,1n,1n,BigInt(k)];
const mat=w=>[...w].reduce((m,k)=>prod(m,digit(k)),I);
const apply=([a,b,c,d],[p,q])=>[a*p+b*q,c*p+d*q];
const cmp=([a,b],[c,d])=>a*d-b*c;
const equal=(x,y)=>x[0]!==0n&&y[0]!==0n&&x.every((v,i)=>v*y[0]===y[i]*x[0]);
const tail=w=>J.map(t=>apply(mat(w),t)).sort((u,v)=>cmp(u,v)<0n?-1:cmp(u,v)>0n?1:0);
const sum=([a,b],[c,d])=>[a*d+b*c,b*d];
const negMat=T.map(x=>-x); // denominator then positive on J
for(const a of "12")for(const t of tail(a))
  need(cmp(t,J[0])>=0n&&cmp(t,J[1])<=0n,"binary invariant box");
need(equal(T,prod(prod(adj(mat("21")),R),mat("12"))),"physical-tip complement");
for(const [a,b] of code)
  need(equal(prod(T,mat(a)),prod(mat(b),T)),"return-conjugacy");
for(const i of [0,1]) for(const p of code)for(const q of code)
  need(p===q||!p[i].startsWith(q[i]),"prefix free");
function expand(front,admissible,covered,depth){
 let result=[],counts=[];
 for(let n=1;n<=depth;n++){
  result=[];
  for(const [p,q] of front)for(const a of "12")for(const b of "12"){
   const u=p+a,v=q+b;
   if(admissible(u,v)&&!covered(u,v)) result.push([u,v]);
  }
  counts.push(result.length);
  front=result;
 }
 return counts;
}
const x=[11n,10n];
const start=expand([["",""]],(p,q)=>{
 if(p>q)return false;
 const [a,b]=tail(p),[c,d]=tail(q);
 return cmp(sum(a,c),x)<=0n&&cmp(sum(b,d),x)>=0n;
},(p,q)=>p.startsWith("12")&&q.startsWith("21"),2);
need(String(start)==="1,0","initial arms not forced");
const census=expand([["",""]],(p,q)=>{
 const [a,b]=tail(p),[c,d]=tail(q);
 return cmp(apply(negMat,b),d)<=0n&&cmp(apply(negMat,a),c)>=0n;
},(p,q)=>code.some(([a,b])=>p.startsWith(a)&&q.startsWith(b)),9);
need(String(census)==="2,2,1,2,2,3,4,2,0","incomplete exact fiber classification");
const lower=[364n,251n,215n,195n],upper=[362n,239n,202n,181n];
for(const [[w],i] of code.map((pair,i)=>[pair,i])){
 const [,,c,d]=mat(w);
 need(lower[i]**25n*(3n*c+4n*d)**7n<=4n**7n*1000n**25n,"dimension lower pressure");
 need(upper[i]**10n*(c+3n*d)**3n>27n*1000n**10n,"dimension upper pressure");
}
const total=xs=>xs.reduce((a,b)=>a+b,0n);
need(total(lower)>1000n&&total(upper)<1000n,"dimension pressure totals");
console.log(JSON.stringify({initial:start,undischarged:census,code,dimensionFiber:["0.14","0.15"],differenceMaxBoxDimension:"0.30"},null,2));

const eps=[1n,10000000n];
const near=(a,b)=>cmp(sum(a[0],b[0]),sum(x,eps))<=0n&&cmp(sum(a[1],b[1]),sum(x,[-eps[0],eps[1]]))>=0n;
const initialNearby=expand([["",""]],(p,q)=>p<=q&&near(tail(p),tail(q)),(p,q)=>p.startsWith("12")&&q.startsWith("21"),2);
const nearby=expand([["",""]],(p,q)=>near(tail("12"+p),tail("21"+q)),
 (p,q)=>code.some(([a,b])=>p.startsWith(a)&&q.startsWith(b)),9);
need(String(initialNearby)===String(start)&&String(nearby)===String(census),"four-branch nearby restriction");
console.log(JSON.stringify({nearbyRadius:"0.0000001",initialNearby,nearby}));

const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
function q3(a,b,c){if(c<0n){a=-a;b=-b;c=-c;}const g=gcd(gcd(a,b),c);return [a/g,b/g,c/g];}
const QA=([a,b,c],[p,q,r])=>q3(a*r+p*c,b*r+q*c,c*r);
const QN=([a,b,c])=>[-a,-b,c];
function sign([a,b,c]){
 if(a===0n)return b===0n?0:b>0n?1:-1;
 if(b===0n||(b>0n)===(a>0n))return a>0n?1:-1;
 return (a*a>3n*b*b)===(a>0n)?1:-1;
}
const QC=(x,y)=>sign(QA(x,QN(y)));
function qm(w,[u,v,t]){
 const [a,b,c,d]=mat(w),A=a*u+b*t,B=a*v,C=c*u+d*t,D=c*v;
 return q3(A*C-3n*B*D,B*C-A*D,C*C-3n*D*D);
}
function realHull(w){const a=qm(w,[-1n,1n,2n]),b=qm(w,[-1n,1n,1n]);return w.length%2?[b,a]:[a,b];}
const all=n=>n?all(n-1).flatMap(w=>[w+"1",w+"2"]):[""];
function bestMissing(n){
 let below=null,above=null,pairBelow=null,pairAbove=null;
 const arr=all(n).map(w=>[w,realHull(n===2?w:"12"+w),realHull(n===2?w:"21"+w)]);
 for(const [l,L] of arr)for(const [r,,R] of arr){
  if(n===2?(l>r||l==="12"&&r==="21"):code.some(([a,b])=>l.startsWith(a)&&r.startsWith(b)))continue;
  const mn=QA(L[0],R[0]),mx=QA(L[1],R[1]),e=[11n,0n,10n];
  if(QC(mx,e)<0){if(below===null||QC(mx,below)>0){below=mx;pairBelow=[l,r]}}
  else if(QC(mn,e)>0){if(above===null||QC(mn,above)<0){above=mn;pairAbove=[l,r]}}
  else throw Error("Unsettled missing cell "+l+"/"+r);
 }
 const e=[11n,0n,10n],out=([a,b,c])=>({q:[a,b,c].map(String),approx:(Number(a)+Number(b)*Math.sqrt(3))/Number(c)});
 return {n,pairBelow,pairAbove,below:out(QA(e,QN(below))),above:out(QA(above,QN(e)))};
}

const wide=bestMissing(2), local=bestMissing(9);
need(String(local.below.q)==="-33019052,20412065,16463855434430"&&String(local.above.q)==="-4534208,2698625,348294185030","exact two-sided cutoff");
need(local.pairBelow.join("/")==="122111212/221212112"&&local.pairAbove.join("/")==="122111211/221212112","closest exceptional cylinders");
need(QC(wide.below.q.map(BigInt),local.below.q.map(BigInt))>0&&QC(wide.above.q.map(BigInt),local.above.q.map(BigInt))>0,"initial exceptions farther");
console.log(JSON.stringify({wide,local}));

