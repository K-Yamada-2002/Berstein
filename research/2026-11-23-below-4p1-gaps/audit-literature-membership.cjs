// Independent membership replay; no exclusion claims.
const cases=[[[["11212","21"],["2121","111333"]],"31",[]],[[["1121211","23"],["21211","331113"]],"2",[]],[[["112232","111333"],["212123112232","111333"]],"",[6]],[[["1122321231121","111333"],["2121231132112","23"]],"",[]],[[["11211212","23"],["2111","111333"]],"",[]],[[["1121121211321","111333"],["2111111","331113"]],"3",[]],[[["1231","12"],["31112113211321112311231121","111333"]],"3",[]],[[["12311231121","111333"],["31112","23"]],"",[]],[[["13322","213331"],["322","213331"]],"",[-2]],[[["1332311111323112311132211132","213331"],["322331332311111323112311132211132","213331"]],"",[5]]];
const rev=s=>[...s].reverse().join("");
function bounds(w){
 let a=1n,b=0n,c=0n,d=1n;
 for(const k of w)[a,b,c,d]=[b,a+BigInt(k)*b,d,c+BigInt(k)*d];
 const x=[b,d],y=[a+b,c+d];return w.length%2?[y,x]:[x,y];
}
const add=([a,b],[c,d])=>[a*d+b*c,b*d], cmp=([a,b],[c,d])=>a*d-b*c;
function h(x,y){return add([3n,1n],add(x,y));}
function ck(x,t){if(!x)throw Error(t);}
const expand=([p,q],n)=>p+q.repeat(Math.ceil(n/q.length)).slice(0,n);
for(const [i,[arms,sep,ties]] of cases.entries()){
 let period=6,rad=33,n0=94;
 ck(arms.every(([,p])=>period%p.length===0),"phase increment");
 const at=j=>{if(j===0)return "3";const [p,q]=arms[j<0?0:1], k=Math.abs(j)-1;return k<p.length?p[k]:q[(k-p.length)%q.length];};
 for(const k of ties){
  ck(at(k)==="3","tied center digit");
  const B=Math.max(...arms.map(x=>x[0].length))+Math.abs(k)+period+1;
  // Beyond this range both sides are periodic with common period 6.
  for(let j=-B;j<=B;j++)ck(at(j)===at(k-j),"tie symmetry");
 }
 const L=h(...arms.map(w=>bounds(expand(w,144))[0]));
 ck(cmp(L,[18n,5n])>0n,"1/2 cap");
 let old;
 for(let n of [n0,n0+period,n0+2*period]){
  const [l,r]=arms.map(w=>expand(w,n)),ring=rev(l)+"3"+r+sep,S=new Set();
  for(let j=0;j<ring.length;j++){
   if(ring[j]!=="3"||j===l.length||ties.includes(j-l.length))continue;
   let v="";for(let k=-rad;k<=rad;k++)v+=ring[(j+k+ring.length)%ring.length];
   if(S.has(v))continue;S.add(v);
   const upper=h(bounds(rev(v.slice(0,rad)))[1],bounds(v.slice(rad+1))[1]);
   ck(cmp(upper,L)<0n,"endpoint "+(i+1)+" periodic off-center comparison "+v);
  }
  const sig=[...S].sort().join("|");
  if(old!==undefined)ck(sig===old,"changed window types");
  old=sig;
 }
 console.log({endpoint:i+1,ties,windows:old.split("|").length,passed:true});
}
// For every n=n0+6k the cuts have the same phases. A radius-33 window
// cannot cross a full periodic section and n0-2*33>=6 pure centers contain
// every phase, so the off-center checks persist for every approximation.
// At the marked center j=0 and tied centers j=k, heights converge to
// those of their limiting fixed positions. Exact reflection makes the
// limiting heights equal (finite approximants need not be symmetric).
// Other phases are strictly below; digits 1/2 have height at most 3.6.
