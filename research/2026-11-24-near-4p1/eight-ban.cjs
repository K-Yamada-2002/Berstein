
const digits="123", A="12123121231211", B="2123313312111";
const rules=["131","2313","3132","323","23121","12132","22312","21322"];
const old=[...rules,"23122","22132"];
const J=[[2637n,10000n],[7914n,10000n]], S=10n**26n;
const rev=w=>[...w].reverse().join("");
const cmp=([a,b],[c,d])=>a*d-b*c;
const add=([a,b],[c,d])=>[a*d+c*b,b*d];
const mul=([a,b,c,d],k)=>[b,a+b*BigInt(k),d,c+d*BigInt(k)];
const M=w=>[...w].reduce(mul,[1n,0n,0n,1n]);
const cf=([a,b,c,d],[p,q])=>[a*p+b*q,c*p+d*q];
const upper=w=>cf(M(w),J[1-(w.length%2)]);
const height=(l,r)=>add([3n,1n],add(l,r));
const assert=(ok,s)=>{if(!ok)throw Error(s);};
const legal=(w,rs=rules)=>rs.every(f=>!w.includes(f));
const floor=([a,b])=>a*S/b, ceil=([a,b])=>(a*S+b-1n)/b;
const words=n=>n?words(n-1).flatMap(w=>Array.from(digits,k=>w+k)):[""];
for(const d of digits)for(const x of J){
 const y=cf(M(d),x);
 assert(cmp(y,J[0])>=0n&&cmp(y,J[1])<=0n,"J");
}
let count=0,max=[0n,1n];
const arms=words(5).map(w=>[w,upper(w)]);
for(const [a,x] of arms)for(const [b,y] of arms){
 if(!legal(rev(a)+"3"+b))continue;
 count++;
 const h=height(x,y);
 if(cmp(h,max)>0n)max=h;
}
assert(count===19160&&ceil(max)===409955284852532146401591403n,"local cap");
assert(legal(A.slice(-5))&&legal(B.slice(-5)),"core seams");
const core=rev(A)+"3"+B;
for(let i=0;i<core.length;i++)if(core[i]==="3"&&i!==A.length){
 assert(cmp(height(upper(rev(core.slice(0,i))),upper(core.slice(i+1))),[4094951n,1000000n])<0n,"fixed peak");
}
const cap3=new Set(["313","1213","213"]),cap1=new Set(["2231","2132"]);
const contexts=rs=>[...new Set(rs.flatMap(f=>Array.from(f,(_,i)=>f.slice(0,i))))].sort((a,b)=>b.length-a.length);
const ds=contexts(rules);
assert(ds.length===20&&rules.every(w=>rules.includes(rev(w))),"states/reflection");
for(const c of ds){
 const bridge=cap3.has(c)?"322":cap1.has(c)?"122":"22";
 assert(legal(c+bridge+"22222")&&ds.find(s=>(c+bridge).endsWith(s))==="22","bridge");
}
const Q=10n**38n,N=41421356237309504880168872420969807856n;
assert((N+Q)**2n<2n*Q*Q&&(N+Q+1n)**2n>2n*Q*Q,"sqrt2");
function point(a,b,band){
 const v=(w,j)=>cf(M(w),[N+BigInt(j^(w.length%2)),Q]);
 const h=(a,b,j)=>height(v(a,j),v(b,j));
 const lower=h(a,b,0), upper=h(a,b,1);
 assert(floor(lower)===band&&ceil(upper)===band+1n,"point");
 const w=rev(a)+"3"+b;
 for(let i=0;i<w.length;i++)if(w[i]==="3"&&i!==a.length){
  assert(cmp(h(rev(w.slice(0,i)),w.slice(i+1),1),lower)<0n,"point peak");
 }
}
const a="12123121231211221231",b="21233133121111133133";
for(const [w,p] of [[a,A],[b,B]])assert(legal(p.slice(-4)+w.slice(p.length)+"22222"),"new membership");
assert(!legal(A.slice(-4)+a.slice(A.length)+"22222",old),"old ban");
point(a,b,410000000019779846545262969n);
point("121221112212331121111","212212123123121231",409999999982064502476599748n);

function reject(rs,L,H,steps){
 const ds=contexts(rs),ctx=w=>ds.find(s=>w.endsWith(s));
 const next=(s,d)=>legal(s+d,rs)?ctx(s+d):null;
 const e=(s,low)=>{
  let w="";
  for(let k=0;k<48;k++){
   const row=Array.from(low===(k%2===0)?"321":digits);
   const d=row.find(d=>next(s,d)!==null);
   assert(d!==undefined,"dead state");w+=d;s=next(s,d);
  }
  return cf(M(w),J[low?0:1]);
 };
 const ext=new Map(ds.map(s=>[s,[e(s,true),e(s,false)]]));
 const node=(m,s,p)=>[m,s,p,floor(cf(m,ext.get(s)[p])),ceil(cf(m,ext.get(s)[1-p]))];
 const kids=([m,s,p])=>Array.from(digits,d=>next(s,d)===null?null:node(mul(m,d),next(s,d),1-p)).filter(Boolean);
 let f=[[node(M(A),ctx(A),A.length%2),node(M(B),ctx(B),B.length%2)]];
 for(let k=0;k<steps;k++){
  f=f.flatMap(([a,b])=>a[4]-a[3]>=b[4]-b[3]?kids(a).map(x=>[x,b]):kids(b).map(x=>[a,x]))
    .filter(([a,b])=>3n*S+a[3]+b[3]<=H&&3n*S+a[4]+b[4]>=L);
 }
 assert(f.length===0,"excluded band");
}
reject(old,410000000019779782190000000n,410000000019779948320000000n,11);
reject(rules,409999999982064498615680000n,409999999982064522012914000n,14);
console.log("Verified");

