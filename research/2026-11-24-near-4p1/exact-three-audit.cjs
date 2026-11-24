// Independent integer check of three exact minima. Run: node exact-three-audit.cjs
const T=10n**14n, J=[[1n,4n],[4n,5n]], DIGITS=["1","2","3"];
const cases=[
 [410007383579918n,410007383628780n,"12112212112121","21113231112121"],
 [410007386913829n,410007386962496n,"121221111221121","212213312112121"],
];
const assert=(p,msg)=>{if(!p)throw Error(msg);};
const cmp=([a,b],[c,d])=>a*d-c*b;
const add=([a,b],[c,d])=>[a*d+b*c,b*d];
const rev=w=>[...w].reverse().join("");
const V=(w,[a,b])=>[...w].reduceRight(([x,y],d)=>[y,BigInt(d)*y+x],[a,b]);
const hull=(w,I=J)=>I.map(r=>V(w,r)).sort((x,y)=>cmp(x,y)<0n?-1:1);
const plus3=(x,y)=>add([3n,1n],add(x,y));
const n3=w=>w.split("3").length-1;
function outer(lo,hi,max){
  let rows=[["","",0]],counts=[];
  for(let i=1;i<=max;i++){
    const next=[],cache=new Map();
    function get(w){
      if(!cache.has(w))cache.set(w,hull(w));
      return cache.get(w);
    }
    for(const [l,r,c] of rows)for(const a of DIGITS)for(const b of DIGITS){
      const n=c+Number(a==="3")+Number(b==="3");
      if(n>1)continue;
      const s=l+a,t=r+b, L=get(s),R=get(t);
      const upper=plus3(L[1],R[1]), lower=plus3(L[0],R[0]);
      if(cmp(upper,[lo,T])<0n||cmp(lower,[hi,T])>0n)continue;
      const ceiling=cmp(upper,[hi,T])<0n?upper:[hi,T];
      if(n===1){
        const w=rev(s)+"3"+t, j=s.includes("3")?rev(s).indexOf("3"):i+1+t.indexOf("3");
        if(cmp(plus3(get(rev(w.slice(0,j)))[0],get(w.slice(j+1))[0]),ceiling)>0n)continue;
      }
      next.push([s,t,n]);
    }
    counts.push(next.length);rows=next;
    if(!rows.length)break;
  }
  return {counts,rows};
}
const square=(n)=>n*n, S=10n**60n;
let a=0n,b=2n*S;
while(b-a>1n){const m=(a+b)/2n;if(square(m)<2n*square(S))a=m;else b=m;}
assert(square(a)<2n*square(S)&&square(b)>2n*square(S),"sqrt2 bracket");
const tail2=[[a-S,S],[b-S,S]];
const R=20;
for(const [lo,hi,l,r] of cases){
  assert(lo*5n>18n*T&&hi*5n<22n*T&&lo<hi,"search band");
  const z=outer(lo,hi,30);
  assert(z.rows.length===0,"nonempty ≤2 outer hull");
  const L=hull(l,tail2),Rr=hull(r,tail2);
  const mark=[plus3(L[0],Rr[0]),plus3(L[1],Rr[1])];
  assert(cmp(mark[0],[lo,T])>0n&&cmp(mark[1],[hi,T])<0n,"3-witness mark not inside");
  const core=rev(l)+"3"+r, padding="2".repeat(2*R+1);
  assert(n3(core)===3,"wrong number of 3s");
  // For all sufficiently long separating runs of 2s, these windows at the
  // two competing 3s are identical, including in the constant-tail limit.
  for(let i=0;i<core.length;i++)if(i!==l.length&&core[i]==="3"){
    const word=padding+core+padding, p=padding.length+i;
    const left=hull(rev(word.slice(p-R,p))),right=hull(word.slice(p+1,p+1+R));
    assert(cmp(plus3(left[1],right[1]),[lo,T])<0n,"competing three");
  }
  console.log(JSON.stringify({window:[lo.toString(),hi.toString()],atMostTwoCounts:z.counts,arms:[l,r],
   markApprox:Number(mark[0][0])/Number(mark[0][1])}));
}
const point=outer(410000000000000n,410000000000000n,18);
const L=("12"+"12221".repeat(4)).slice(0,18),Rr=("21"+"22112".repeat(4)).slice(0,18);
assert(point.rows.some(([a,b])=>a===L&&b===Rr),"4.1 positive control lost");
