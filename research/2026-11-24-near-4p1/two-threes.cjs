// Each closed interval excludes all binary-arm sums around a single 3.
const cases=[
  [
    "4.10000000394220",
    "4.10000000394291",
    "12122211221123221",
    "21221122212212111",
    [
      "497376112153892105267",
      "27977778406",
      "121311246759790935193"
    ]
  ],
  [
    "4.10000000988498",
    "4.10000000989021",
    "12122111212123211",
    "21221212111222211",
    [
      "43562062366272622518",
      "6720248800",
      "10624893236768030911"
    ]
  ],
  [
    "4.1000003667681",
    "4.1000003678381",
    "12122112222321",
    "21221221112211",
    [
      "123307205835132824",
      "-624634085",
      "30074925343163554"
    ]
  ]
];
const unit=10n**20n, binary=[[1n,3n],[3n,4n]], ternary=[[1n,4n],[4n,5n]];
const reverse=w=>[...w].reverse().join("");
const need=(ok,label)=>{if(!ok)throw Error(label);};
function compare([a,b],[c,d]){
 const n=a*d-b*c;
 return n<0n?-1:n>0n?1:0;
}
function rational(s){
 const [a,b=""]=s.split(".");
 return [BigInt(a+b.padEnd(20,"0")),unit];
}
function cf(w,x){
 for(let i=w.length-1;i>=0;i--)x=[x[1],BigInt(w[i])*x[1]+x[0]];
 return x;
}
const box=(w,interval)=>interval.map(t=>cf(w,t)).sort(compare);
const height=([u,v],[x,y])=>[3n*v*y+u*y+v*x,v*y];
function filter(a,b){
 // In this range the one-3 maximum must have one initial 1 and one
 // initial 2. Reflection permits one orientation.
 const lo=rational(a),hi=rational(b);
 need(compare(lo,[27n,7n])>0&&compare(hi,[29n,7n])<0,"orientation range");
 let pairs=[["1","2"]];
 const counts=[];
 for(let d=1;d<=35;d++){
  pairs=pairs.filter(([x,y])=>{
   const [p,P]=box(x,binary),[q,Q]=box(y,binary);
   return compare(height(p,q),hi)<=0&&compare(height(P,Q),lo)>=0;
  });
  counts.push(pairs.length);
  if(!pairs.length)return counts;
  pairs=pairs.flatMap(([x,y])=>["1","2"].flatMap(a=>["1","2"].map(b=>[x+a,y+b])));
 }
 throw Error("binary outer exhaustion failed");
}
function show([a,b],up){
 const s=String((a*unit+(up?b-1n:0n))/b);
 return s[0]+"."+s.slice(1);
}
function fieldPair(w){
 let a=1n,b=0n,c=0n,d=1n;
 for(const t of w){const k=BigInt(t);[a,b,c,d]=[b,a+k*b,d,c+k*d];}
 const C=d-c,D=c;
 return [(b-a)*C-2n*a*D,a*C-(b-a)*D,C*C-2n*D*D];
}
const result=cases.map(([a,b,l,r,exact])=>{
 const counts=filter(a,b),lo=rational(a),hi=rational(b);
 const pad="2".repeat(54),w=reverse(l+pad)+"3"+r+pad,mid=pad.length+l.length;
 const [L,U]=box(l+pad,ternary),[R,V]=box(r+pad,ternary);
 const lower=height(L,R),upper=height(U,V);
 need(compare(lo,lower)<0&&compare(upper,hi)<0,"witness not interior");
 const others=[...w].flatMap((d,i)=>d==="3"&&i!==mid?[i]:[]);
 need(others.length===1,"need exactly two 3s");
 const i=others[0],off=height(box(reverse(w.slice(0,i)),ternary)[1],box(w.slice(i+1),ternary)[1]);
 need(compare(off,lo)<0,"other 3 higher");
 const [m,n,p]=exact.map(BigInt),[A,B,C]=fieldPair(l),[D,E,F]=fieldPair(r);
 need(p*(3n*C*F+A*F+D*C)===m*C*F&&p*(B*F+E*C)===n*C*F,"radical representation");
 return {window:[a,b],counts,witness:[l,r],exact,bracket:[show(lower,false),show(upper,true)],offCenterBound:show(off,true)};
});
console.log(JSON.stringify(result,null,2));
