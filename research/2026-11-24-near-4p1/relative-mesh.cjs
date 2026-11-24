// Exact certificate for a two-sided relative spectral gap bound near 41/10.
// Run with node. All decisions in the checker use outward BigInt intervals.
// The appended data contain finite left and right continued-fraction words.
// Each terminates in constant 2s. Add n copies of U and V immediately after
// P and Q respectively to obtain the witness at scale lambda^n.
// The normalized distance is divided by the two coordinate factors verified
// below. Successive signed distances on each annulus have ratio less than
// 253/250, and the spans of consecutive annuli overlap.

const rules=["131","2313","3132","323","23121","12132","23122","22132","22312","21322"];
const P="12122",Q="2122",U="23112311",V="1111112221";
const leftGuard=P+"2311",rightGuard=Q+"111111";
const legal=w=>rules.every(f=>!w.includes(f));
const assert=(p,s)=>{if(!p)throw Error(s);};
const S=10n**70n;
function floor(n,d){
 if(d<0n){n=-n;d=-d;}
 return n>=0n?n/d:(n-d+1n)/d;
}
const ceil=(n,d)=>-floor(-n,d);
const rat=(n,d=1n)=>[floor(n*S,d),ceil(n*S,d)];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const neg=a=>[-a[1],-a[0]];
const sub=(a,b)=>add(a,neg(b));
function range(a,b,fn){
 const bounds=a.flatMap(x=>b.map(y=>fn(x,y)));
 return bounds.reduce(([l,h],[x,y])=>[l<x?l:x,h>y?h:y]);
}
const mul=(a,b)=>range(a,b,(x,y)=>[floor(x*y,S),ceil(x*y,S)]);
function div(a,b){
 assert(b[0]>0n||b[1]<0n,"division through zero");
 return range(a,b,(x,y)=>[floor(x*S,y),ceil(x*S,y)]);
}
function sqrt(k){
 let lo=0n,hi=k*S;
 while(hi-lo>1n){
  const m=(lo+hi)/2n;
  if(m*m<=k*S*S)lo=m;else hi=m;
 }
 return [lo,hi];
}
const cf=(word,t)=>[...word].reverse().reduce((v,k)=>div(rat(1n),add(rat(BigInt(k)),v)),t);
const mat=w=>[...w].reduce(([a,b,c,d],k)=>[b,a+BigInt(k)*b,d,c+BigInt(k)*d],[1n,0n,0n,1n]);
const prod=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const adj=([a,b,c,d])=>[d,-b,-c,a];
const det=([a,b,c,d])=>a*d-b*c;
function sameProjective(A,B){
 return A[0]!==0n&&B[0]!==0n&&A.every((v,i)=>v*B[0]===B[i]*A[0]);
}
const pm=mat(P),qm=mat(Q),R=[-10n,11n,0n,10n];
const F=prod(prod(pm,mat(U)),adj(pm)).map(x=>x*det(pm));
const G=prod(prod(qm,mat(V)),adj(qm)).map(x=>x*det(qm));
assert(String(F)==="-26361,19540,-36100,26759","F");
assert(sameProjective(G,prod(prod(R,F),R))&&det(F)===1n&&F[0]+F[3]===398n,"conjugacy");
const [a,b,c,d]=F;
assert(d-a===2n*36100n*1328n/1805n
 && 36100n*(1328n**2n-99n)===b*1805n**2n&&c===-36100n,"fixed roots");
const rt=sqrt(11n),alpha=div(sub(rat(1328n),mul(rat(3n),rt)),rat(1805n)),
 beta=div(add(rat(1328n),mul(rat(3n),rt)),rat(1805n));
assert(sub(beta,alpha)[0]>0n,"ordered fixed points");
const e=add(mul(rat(c),alpha),rat(d)),eb=add(mul(rat(c),beta),rat(d));
assert(e[0]>S&&eb[0]>0n,"attracting root");
const lambda=div(eb,e);
assert(lambda[0]>rat(6313n,1000000000n)[1]&&lambda[1]<rat(6314n,1000000000n)[0],"scale");
const eleven=rat(11n,10n),h=x=>div(sub(x,alpha),sub(x,beta));
const box=[S/4n,4n*S/5n];
for(const z of [h(cf(leftGuard,box)),h(sub(eleven,cf(rightGuard,box)))])
 assert(z[0]>-S/4000n&&z[1]<S/4000n,"uniform coordinate bound");
const distortionLow=rat(9995n,10000n),distortionHigh=rat(10006n,10000n);
// (1-lambda^n h(X))(1-lambda^n h(Z)) has positive factors.
assert(9995n*4001n**2n<10000n*4000n**2n
 &&10006n*3999n**2n>10000n*4000n**2n,"distortion values");
const rt2=sub(sqrt(2n),rat(1n)),cache=new Map();
function value(w,side){
 const key=side+w;
 if(!cache.has(key)){
  const [prefix,block,guard]=side?[Q,V,rightGuard]:[P,U,leftGuard];
  assert(w.startsWith(guard),"guard "+w);
  const tail=w.slice(prefix.length);
  // Length of a block is at least the longest forbidden word.
  // Both the repeat seam and padding seam occur by two insertions.
  for(let n=0;n<=2;n++)
   assert(legal(prefix+block.repeat(n)+tail+"22222"),"legality "+w);
  const x=cf(w,rt2);
  cache.set(key,side?h(sub(eleven,x)):h(x));
 }
 return cache.get(key);
}

function certifyBand(rows,sign,limit=10109n){
 const byLower=(x,y)=>x[0]<y[0]?-1:x[0]>y[0]?1:0;
 const rowBounds=[];
 for(const [w,z] of rows){
   const hx=value(w,0), hz=value(z,1);
   let t=mul(sub(alpha,beta),sub(hx,hz));
   if(sign===-1)t=neg(t);
   rowBounds.push([t,div(t,mul(sub(rat(1n),hx),sub(rat(1n),hz)))]);
 }
 rowBounds.sort(([a],[b])=>byLower(a,b));
 const points=rowBounds.map(x=>x[0]), exactZero=rowBounds.map(x=>x[1]);
 assert(exactZero[0][0]>0n,"positive distance at n=0");
 const bound0=exactZero.slice(1).reduce((m,t,i)=>{const v=ceil(t[1]*S,exactZero[i][0]);return v>m?v:m;},0n);
 // For n>=1, |lambda^n h|<(6314/10^9)/4000< 2*10^-9.
 assert(6314n*500000000n<1000000000n*4000n,"fine uniform guard");
 const fine=rat(1n,500000000n)[1];
 const fineRatio=div(mul([S+fine,S+fine],[S+fine,S+fine]),mul([S-fine,S-fine],[S-fine,S-fine]))[1];
 assert(points[0][0]>0n,"positive distance");
 assert(points.every(p=>p[1]*distortionHigh[1]<S*rat(1n,1000000n)[0]),"marked height above bulk cap");
 let near=0n;
 for(let i=1;i<points.length;i++){
  const q=ceil(points[i][1]*S,points[i-1][0]);
  if(q>near)near=q;
 }
 const worst=ceil(near*distortionHigh[1],distortionLow[0]);
 assert(worst*250n<253n*S,"old relative gap bound");
 const boundPositive=ceil(near*fineRatio,S),bound=bound0>boundPositive?bound0:boundPositive;
 assert(bound*10000n<limit*S,"relative gap bound");

 const first=points[0],last=points.at(-1);
 assert(last[0]*distortionLow[0]>S*rat(1n,10000000n)[1],"outer reach");
 assert(lambda[0]*last[0]*distortionLow[0]>S*first[1]*distortionHigh[1],"annulus overlap");
 return {sign,points:points.length,first:Number(first[0])/Number(S),last:Number(last[1])/Number(S),worst:Number(worst)/Number(S), bound0:Number(bound0)/Number(S), boundPositive:Number(boundPositive)/Number(S)};
}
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
const digits64="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
function readRows(data,count){
 const digits=[...data.replace(/\s/g,"")].map(c=>{
  const i=digits64.indexOf(c);
  assert(i>=0,"packed witness digit");
  return i.toString(4).padStart(3,"0");
 }).join("");
 const words=digits.split("0"),rows=[];
 for(let i=0;i<count;i++)rows.push([leftGuard+words[2*i],rightGuard+words[2*i+1]]);
 assert(words.length>=2*count+1&&words.slice(2*count).every(w=>w===""),"packed witness length");
 return rows;
}
// Each character encodes three base-4 digits. Zero ends a word.
// The fixed guards are omitted from the encoded words.
const minus=readRows(`
tZa1VKlalqLWWtUqVqWi1lrXKlaltS1lrWipWpbktZatVUqVqbbLWWrVKlam1LWWrXKlam1y1lq1UqVqbotZauSpWptUtZauSpWp
tS1lqypWpstZauUqVqbktZavUqVqbotZavypWpvLWWr0qVqby1lr98qVqVZctZatWypWpp8tZatVKlammi1lq1SpWppUtZatVKla
mli1lq5KlammLWWroqVqaVS1lq1ipWpqktZatSpWpqS1lq6ypWpqy1lq4qVqaktZaukqVqa9LWWrkqVqay1lq8qVqay1lqpKlam4
tZarVKlam1y1lquKlam5S1lqlipWppktZapVKlamlS1lqnypWpqVi1lqmipWpqUtZatSpWply1lq1SpWpllLWWroqVqZfLWWqsqV
qastZaripWppZLWWqlKlampLWWuVSpWpWotZa6ypWpWktZaypWpUtZa5UqVqVmLWWuipWpWUtZa6UqVqVlUtZa6SpWpWYtZa55f2
KlalffLWWubKlalfLWWuXKlalfLWWusqVqV9LWWuoqVqV5LWWtSpWpWi1lrVUqVqVpLWWtaKlalZVLWWtSpWpWS1lrVKlalZS1lr
VKlalZLWWtcqVqV9LWWtcqVqVy1lrUqVqVy1lrVcqVqV5LWWtWKlalfLWWtXKlalctZamYqVqaZLWWpsqVqai1lqaSpWpqS1lqZU
qVqaotZanypWppbLWWpkqVqay1lqVVKlamWi1lqVKlamUtZalVKlamVS1lqXKlamYtZal8qVqZlS1lqWUqVqZlLWWrUqVqfi1lq5
Klan1LWWr8qVqfi1lq9Klan9LWWplSpWplYtZamSpWplctZap/f/Klan3y1lqnypWp+ktZapUqVqfUtZapSpWp8tZaqypWp9LWWq
ipWp8tZa9///Klam22y1lr1Klam1LWWvUqVqbi1lr6Klam/LWWv3/9ipWpvfLWWuWUqVqbbLWWubKlam5LWWuipWptS1lrqKlam5
LWWukqVqb0tZa+SpWpqi1lrnypWppaLWWuKlamktZa5ipWpqS1lrrKlamrLWWuUqVqay1lripWprLWWvUqVqZctZa1ypWppXLWWt
YqVqaVLWWtVKlamlLWWtYqVqaktZa98qVqZtVLWWvUqVqZotZa6SpWplWLWWuipWplctZa5KlamYtZa5KlamZLWWuipWpmUtZa1U
qVqZbLWWtYqVqZXLWWtUqVqZUtZa1ypWpmLWWtYqVqZlLWWtVKlamZS1lrWUqVqZ8tZa1VSpWpny1lllYqVq5ktZZaVKlatctZZa
fKlatfy1llmypWr1S1lr0qVqfS1lr4qVqfUtZa/Klan8tZa5Klan0tZa5UqVqfy1lroqVqfy1llpUqVq5YtZZaVKlauYtZa1ypWp
9LWWtYqVqfLWWtVSpWp+LWWWypWrktZZbWYqVq55LWWWnypWr2YtZZbkqVq/LWWW1ypWr5LWWWypWr0tZZbbKlavff/LWWX38qVq
m2y1llypWqVLWWXpKlapVi1ll5UqVqlWLWWXKlapS1ll5KlapYtZZeeSpWqWfy1ll5KlapctZZfSpWqWUtZZVypWrVy1llXKlatV
LWWVcqVq1LWWVfKlatctZZVoqVq1ctZZVlKlatYtZZVipWrUtZZVipWrXLWWVbb/ypWrXp8tZZVXKlatUtZZVWKlatVLWWVVKlat
S1llVbb8qVq16fLWWVaKlauktZZVm2ypWrnly1llWKlauS1llW2ypWrnly1llVcqVq6LWWVVUqVq6S1llWypWr1LWWVWipWrpLWW
VVypWr8tZZaKlapS1llsqVqlctZZZoqVqqUtZZZnypWql6S1llmKlaqUtZZZZKlaqktZZZWKlaqVS1lllSpWqktZZaypWqstZZas
qVqr0tZZSpWotZZaUqVqqLWWWsqVqpXLWWWWKlarktZZZYqVqtS1lllypWq1ctZZa1f/Klar3y1llrKlarLWWWpKlarUtZZaUqVq
tS1llsqVqvLWWW1KlarktZZVnypWqV6LWWVZSpWqVi1llWipWqVUtZZVZKlapktZZVcqVqmUtZZVcqVqmy1llVVKlapVLWWVVkqV
qlktZZVZKlapVLWWVcqVqotZZVypWqly1llWUqVqqy1llWypWqotZZVoqVqpUtZZVsqVqpLWWVWypWqtS1llaf/8qVqltstZZWsq
Vqli1llZSpWqWLWWVkqVqlLWWVnypWqX0tZZXKlapUtZZWypWqstZZWypWqrLWWVrKlaqi1llaKlaqUtZZWSpWqi1llZSpWqktZZ
XypWqstZZXypWqotZZXypWqlLWWXypWpXLWWWlKlalmLWWWKlalLWWW1KlalmLWWWVSpWpVi1lplSpWtbLWWmkqVrWS1lpsqVrWU
tZaZSpWtVLWWpsqVr/LWWpkqVr9LWWrKla5UtZasqVrly1lqlKla5UtZapSpWuWLWWqypWuUtZauKla6UtZapKla6y1lqSpWuS1l
qbKla5UtZeVKlaaS1l5ZSpWmli1l5bKlaaYtZeXypWmmy1l5eipWmny1l6ypWmstZepipWmtS1l5VSpWm5LWXlYqVptS1l5SpWmy
1l5cqVpstZeXKlabUtZepcqVpp8tZemKlaaVS1l6SpWmktZetX//Klab3y1l6ypWm5LWXr3//ypWm6fLWXqypWm4tZeqKlabVLWX
pKlabLWXpipWm1LWXp9//ypWm22y1l9UqVpXy1l9cqVpXktZffKlaVly1l9+KlaVrUtZfpKlaV4tZfoqVpXy1l9UqVpWi1l9SpWl
YtZfp8qVpWfWYtZfrV/fKlaVm2y1l+UqVpWVLWXypWlS1l+SpWlaLWX9KlaVlLWX+KlaVpS1l9SpWlVLWX1UqVpVVLWX3ypWlWXL
WX2SpWlWS1l9UqVpVi1l+SpWlVi1l+SpWlVUtZfkqVpVXLWX4qVpVstZf1KlaVVy1l+SpWlWS1l/KlaVS1l5UqVpXLWXlUqVpXy1
l5YqVpXy1l5KlaVi1l5WKlaVlS1l5SpWlZLWXlUqVpWi1l5VypWlbLWXlkqVpWy1l6SpWlctZesqVpWbLWXqSpWlZS1l5bKlaVXL
WXmipWlWktZflKlaWotZfypWlpLWX6fKlaWXpLWX9KlaWstZfkqVpZUtZf1KlaWWLWX/KlaWbLWX9KlaWYtZfWKlaX0tZfWKlaXk
tZeipWlXLWXnkqVpbotZeZKlaWy1l5sqVpbLWXlcqVpbUtZebKlaWstZeVSpWlpLWXlipWlpS1l5kqVpZi1l5rKlaWfLWXlkqVpZ
YtZelKlaWy1lypWlLWXnypWl/LWXmipWl9LWXkqVpctZeVKlaXy1l5YqVpfLWXlKlaXLWXlypWly1lm1Kla/LWXrKlaXy1l6kqVp
eS1l6UqVpeS1l6f3/8qVpeny1lmUqVry1lmpKla5stZZpKla6LWWaypWui1lmVSpWuYtZZlypWustZZmKla5S1lmfKla5aLWWbyp
WtbLWWaSpWtYtZZrKla1i1lmoqVrVUtZZ+kqVrnktZZ8qVrli1lnypWustZZn9//Kla1tstZZnypWtVZLWVrKlZVWS1la98qVlVb
by1laoqVlVZLWWfypWtctZZ8qVrWi1lnypWtVLWWfypWtXLWVtcqVlWy1lbbKlZVtctZWbKlZWstZWZipWVlstZffKlatWS1l9ip
WrXLWX2KlauS1l9UqVq8tZfkqVq1LWX5KlauLWX9KlauLWX8qVq8tZVrUqVl+ktZVWUqVllUtZVXKlZZXLWVVaypWWtS1lVWKlZa
ktZVVXKlZaktZVVsqVlpS1lVWsqVlp8tZVVSpWWlLWVVoqVlry1lVSpWWLWVVkqVlqLWVVsqVlpLWVVWKlZbktZVVYqVltS1lW/K
lZZ8tZVsqVlmS1lWypWWS1lW98qVlm28tZVpSpWWZLWVbKlZZXLWVaypWWYtZVpKlZZXLWVaSpWWVS1lWsqVllS1lWVKlZZi1lWZ
KlZZktZVnypWWZYtZVlUqVllUtZVlipWWWS1lW1KlZaWLWVaKlZay1lUqVlLWVaUqVlpS1lWlKlZaYtZVrKlZaS1lWWKlZaktZVl
SpWWotZV4qVlmy1lX0qVllUtZVypWWVLWVeSpWWWLWVeUqVlly1lWSpWWy1lWfKlZbpLWVfSpWWstZV55KlZa1ctZVVUqVlWi1lV
bkqVlWfLWVVoqVlWUtZVUqVlUtZVXKlZVlLWVVWKlZVWS1lVXKlZVYtZVVKlZVS1lVVSpWVWLWVXypWVrLWVXKlZWXLWVXypWVlS
1lVlKlZWi1lVKlZUtZVZSpWVlLWVWVKlZWYtZVaypWVmLWVWypWVktZVVUqVlbLWVVVKlZWlLWVVUqVlaLWVZcqVlWi1lWYqVlWU
tZXnypWa1UtZX8qVmstZX0qVmstZWfKlZtctZWfKlZustZWZKlZuLWVmipWbktZWVipWbUtZXKlZly1leeSpWZeXLWV/SpWZeLWV
8qVmWS1leipWZWS1leXKlZlfLWV9KlZlUtZX0qVmVi1leKlZmy1lZUqVmotZWVSpWaktZWVSpWay1laypWaS1lasqVmmLWVpipWa
ZLWVrKlZqLWVqSpWaktZWipWay1lbKlZpS1lbypWastZWVSpWZYtZWXKlZlktZWVKlZlS1lZ/KlZmXLWVkqVmS1lZipWZktZWVcq
VmbLWVpSpWZYtZWoqVmVUtZWkqVmVS1laVKlZlYtZWnypWZXotZWsqVmYtZWypWZXLWVpKlZmLWVpSpWZktZWypWZstZW1KlZmot
ZW1KlZmYtZW5KlZny1apKl+UtWqipflUtWqfKl+tUtWqVKl+otWipfLVqVSpfmLVqUqX5S1alSpflS1akqX5LVqYqX5UtWpYqX6S
1alSpfpLVqYqX6y1amKl+ktWp8qX6Vy1avKl9fLVqypfWS1asqX1stWrUqX1XLVq5Kl9VstWoqX1LVqlSpfVYtWqKl9VLVqlKl9W
LVqrKl9XLVrKl8tWunypfp/LVrWypfrLVrVKl+lLVqKl9LVqoqX2VLVqvSpfZ8tWpbKl9stWpSpfYtWpYqX2UtWvypfXLVWfKllZ
WLVWfypZWXLVWZ8qWVtctVZWypZVZLVWVkqWVWi1VlXKllVYtVZfSpZVrLVWXypZVli1VlKllUtVZaKllWVLVWVVKllWy1VsqWWL
VW8qWWrLVW8qWWstVbVKllly1VtSpZZYtVbVKlllYtVbkqWWWy1VtUqWWaLVWpipZbUtVaVKllqS1VqypZaS1VqSpZaS1VqipZak
tVa1KllpYtVaUqWWUtVaWKlllUtVfSpZXLVX0qWV8tVfipZXy1V/SpZX0tVaKllktVeSpZXLVXlipZXktVcqWVy1V9Kllay1V9Sp
ZWlLVX1KllbLVXmSpZWWLVXipZWS1V5KllaLVVmKlrUtVWVypa1S1VZUqWtS1VZoqWuUtVWVypa6LVVmypa9LVVlcqWvLVVqKlrV
S1VaSpa1S1VaSpa1LVVrKlrlLVVqKlrktVW2ypa19LVVvKlri1VbbKlrpYtVW8qWvLVVtsqWvWy1VZVKlqZLVVmUqWpYtVWVUqWp
WLVVlUqWpYtVWrKlqfLVVipaktVWkqWpi1VZVKlqotVWVtvfKlqn98tVWXKlqktVVcqWtUtVUqWi1VVkqWtS1VVypa5LVVipastV
WkqWrLVVp8qWrVctVWypastVW2ypataLVVVUqWuLVVVKlrLVVVsqWvy1VV6KlqfLVVXKlqS1VVlypany1VVoqWpktVVZKlqVS1VV
rKlqWy1VVVKlqZLVVVipamS1VVlKlqotVVaKlqlLVVWypapLVVVSparLVVWypatS1VaSpaVS1VbKlpVy1VZsqWmy1VZsqWmi1VZU
qWmi1VZrKlpny1VZVKlpmLVVpSpabLVVpKlpotVWVSpafLVVtsqWmui1VbUqWmVLVVqipafLVVp/fKlp/fy1VVUqWlktVVVKlpbL
VVWSpaVi1VVlKlpXLVVVSpaVUtVVUqWlUtVVvKlpctVVrKlpfS1VWkqWlotVVkqWlktVVkqWlstVVW2ypabby1VVSpaYtVVWKlpl
LVW4qWuS1VuKlr0tVaUqWtS1Vpipa5LVWrKlrpLVWsqWstVaypa8tVbbb//KlqWf3y1Vlypa1LVWWKlrXLVWUqWstVZSpa8tVaip
alS1VpKlqi1VpSpapS1VqKlqktVaKlqy1VlkqWpUtVZXKlqYtVZvKlqfLVWZcqWp8tVZsqWpVLVWVKlqktVZsqWqy1VmSpaotVZK
lqy1VvKlpXLVWsqWli1VtvKlptstVWypbVS1VVcqW/S1VVkqW6LVVbKlvS1VVUqW6LVVVipbpLVVbbKlueXLVVYqW5LVVZKluS1V
WUqW6LVVVipbWS1VVlypbbLVVVypbVLVVYqW1y1VWipbWy1VWKltUtVVkqW1S1VXypbVS1VXKltXLVtsqWfYtW1SpZ9LVtekqWff
LVXypaYtW6Kln0tW55SpZ98tW9Klny1VpSpb0tW228qWZ98tW1cqWZ8tW1UqWZktW1ypZmLVtSpZlS1bKlmS1bkqWZstW4qWZUtW
9/KlmbbLVtUqWaS1bXKlmktWypZLVteipZtstW6Klm8tW5Klmy1bypZstWqypZ9LVqfKln2y1a8qWfy1a1Kln1LVpVKlmVLVp8qW
astWkqWYtW2ypZXlLVtSpZXLVttsqWVp/LVsqWVy1bp8qWVn8tWKlktWpKlmi1a98qWa1ctWtSpZqS1a1XKlmny1a4qWbUtW1SpZ
bLVp8qWV9LVpsqWVy1aVKllctWmypZWy1aWKllZS1aYqWVVLVpkqWVctWrKllYtWpSpZWi1asqWVUtWsqWVstWmypZay1aVSpZaL
VpVKlllLVlUqWaLVlVKlmlLVlYqWaS1ZvSpZny1ZtsqWZXotWaSpZlS1ZmKlmZLVmUqWZS1ZKlktWZSpZotWfKlmVS1ZlUqWbUtW
WUqWVYtWVipZWS1ZUqWVLVlVKllVLVlVKllWLVlypZZLVlkqWWS1ZbKllktW9KlqUtW8qWrLVtSpaXLVtsqWlaLVsqWlLVvKlpS1
bUqWmS1aVKlqi1aVSpastWrKlqS1alKlqUtWsqWpLVpVKlpYtWlipaVS1aYqWmS1akqWli1akqWlS1aKlpLVq8qWny1aypaZLVrV
Klp8tWVYqWtS1ZZKlqi1ZYqWrLVlaoqWp8tWVsqWqLVlypaVy1ZZKlpUtWrKlustXl6Klm2y1ekqWbLV8qWVy1fKllS1fSpZVLV8
qWVS1eXKllfLV5SpZWLVypZUtX9KllrLV/KllktXnypZby1eVKllotXpKllstXkqWXLV6ypZfLVmipb8tWSpbLVmSpbi1ZoqW1S1
Z8qW6S1Znypbbi1Z8qW1ctX3ypa1ctX0qWvLV/Klry1VXKlWVy1VVUqVai1VWKlWstVVUqVby1VvSpVny1VsqVZLVWKlWS1VoqVZ
UtVZKlWS1VlKlWUtVaSpVqLVWsqVaS1VypVktVeKlWVy1VypVly1V8qVay1VWKlVZLVVcqVVktVVSpVVLVVypVZS1VaKlVpLVVkq
VWS1Vb0qVWfLVVVKlVotV8qVrLVZ8qVtctVnypW5i1WYqVvLVcqVlLVfKlZYtV9KlZVLVcqVktVlUqVqS1WsqVpLVaSpWktVqKla
ktVtSpWli1WUqVlLVZ8qVmXLVZipWZLVaSpWWLVaSpWVLVaypWYtVpKlZi1WypWS1W9KlZ8tVVVcqVtstVWypWktVWSpWstVVSpW
lLVVVKlai1VWypWstVXypWVy1VZKlZUtWVKlWS1ZZKlWotWVSpVotWYqVZS1ZsqVay1bKlVstWoqVVVLVrKlVUtWkqVWLVpKlVkt
WoqVWUtWlKlVy1ZUqVVUtWZKlVZLVmipVVUtWWKlVktWVSpVZLVmKlVstWVypVctWbbypVffLVmYqVXy1Z8qVXotW1KlbUtW8qVs
tW1KlaYtW1Klai1bypWstWlKlaS1bKlZctWsqVqy1esqVWy1fypVctXkqVXLVkqVstWVUqVrLVmSpWktWfKlaVS1ZVKlZUtWWKlZ
ktW4qV5S1aSpXy1aYqV6y1a98qV55ctXypWy1eSpWy1fKlaLV4qVpLV4qVrLV9KlZUtXlKlZYtX8qVmS1cqVktXp/fKlZ/fy22yp
erLbbKl5sttWipefLbbbypfp8tsqXLbipeS255Kl55S29cqXny28qX8tvKl9Lb3ypffy1kqZLWZKmZL1Ur8vrivfL6Ur2VL6Ur2i
+l6K9tsvlsr3y+Xor2fL5ZK9lL5SvYvltsr228vmSvZL6ivWS+ivXL5Yr1VL5WK9VS+WSvWS+ZK9VS+bK9YvmSvWS+kr6S+or6S+
sr6L6Svkvor5L69K+eS+VK+i+WK+VL+ivVcvyvUv0r1S/Ur1i/Yr1sv2yvXL5K/L5iv1L/K+L/Svly/nkr5ei9lK5VS9pK5WL2yu
VsvZSuWy9VSuay9VK5i9YrmS9ZSuZS9aK5pL1yuZS9VUrlYvVUrlUvVK5S9VSuWL2fK65YvfK6XL30rpXL2UrqL0ri9lK6UvZium
S9pK6VL22yulei9vSuny9VSusvormy+VK5kvlK5i+ZK5lL58rmsvorlUvpK5YvqK5ZL5K5Uvnl4rlbbL5VK5aL5K5S+bK5fS+fK5
fL98rm9L/K5VS/krlWL9XK5XL+SuWi/p8rln8v1K5ZL9Urly+Sui+VSulS+YrpUvmSumL/K6y/orry/K4v1K6i/iulS/UrpUv1Su
mL9nyun9LnyvouaK9VLmyvVS5sr1kuZK+LmVK+i5lK+UuaSvoubK+svfK16LlSvUvZK1y9lK18vbK15L2fK1n8vfK1pS9XK1y9WK
18vStS9pK1svVK1kvVcrWYvVitaS9YrWUvUrWL2StVS9itVS9krVsupcr3y6yvVy6K9LqSvVS6lK9Yuq1cr198ulSvYubK5ZLnyu
rLnkrpYuZK6y5lK6y5SuS5W2yuWfy5VSuXLlkrlS5SuUuVyusuVsrry5VSupLlZK6YuVYrpUuUri68rn0uvK5kuvfK5tvLqK5kuo
rmy6yuVS6krlUulUrmy6fK5lUulSuVJmyVVSZtSVVZiZtSVVfJmfJVb0mZJVbJmV9JVbbJmSVWJmVJVaSZlSVWiZlJVaJmYlVlSZ
klVkmZSVWUmaklVqJmlSVWomayVWXJmolVlUmbbJVa1cmZslV8mVJVVJlZ8lVXlSZbyVVlyZaSVVrJpklX0molWSalJVlSa1SVay
ayVayaiVZSaslWUmvJVpJqbJVrJqVJVqJqSVaSapJVqJq1SVasmlSVZUmmSVZkmmfJVm1iaYlWVJpklWVJpclWrJpbbJVq1cmlYl
WpJpVJVpJpiVayaaJVqyaZJVqJpWJVtSafJVpYmklWyaZJVsmnyVbom9JVmSbyVZJrUlVfJryVV8mtSVVlSa1JVWkmslVbJqJVXJ
rUlVVyayVVUmiVVJqyVViatXJVW2yamJVVVJqJVVSbolW1JtslWqybXJVsm1UlW4m2yVb8mnyVVlcmlyVVZJrUlVlUmtSVWZJqJV
bJqklVpJqfJVZrJqiVWVJqyVWbJvSVVyZlSVpSZklaJW1UltslViWlSVWUlpolVolpklVWSWlYlVSWlJViWslWWJa1JVmSWtSVSW
iVXJbyVXJbklV8luiVWJbyVWiW5JVbJbiW4lmVJbUlmolslklslmyW98lm28lpSWZUlolmSWlJZoltsllfSWyWVyWptZ/r8lm222
yWtXJZtslvJZVUlpJZXJaYllbJaf39//yWVbb3yWiWVJaiWVUllXJZslmUlmYlmyWaJZ8lmViWZSWbJZ/f0lmn98llsllVJZVSWV
UllyWWJZSWUlliWWSWaSWVYlvJayW1JaolvJarJbbJaXoltslpWyW8lpSWolqSWslqUlpiWlUlp8lprJaiWlSWiWklrJaZJZXp8l
r39JZtslrV4l8llUl6JZWSX1JZaJfyWWSXlJZaJeeXJZffJesll8llyW8llXJb0llUluSWWJbVJZiW8lklsl9iWtSX8lrJeeSWtX
JfJasl5SWpJcliX0lpkl4lpSXlJaYl6VJafJWfJVXlJfiW9JWYlVbJWfJVVXJWSVVSViVVJWn8lVbbJW28lVbbJWyVVXJVslWbJV
olWVJVlJVlJVpJVpJV8lWWJVyVZclXyVaiVfJVvJVWJVWSVVUlVVJVclVslVyVWUlVolVlJVVSVWyVYlVUlWSVVSVyVpJXJWJX8l
ayVlSVtSVlJWyVyVlJXJWVJWVJWslayVqJW8laslZUlZYlZ8lZpUlZSVmyVpJWVyVolZklVSVslVJWiW8lVXJbbyVW2yWiVVSWn8
lVtslpSVWiWslViWZJVWJZklVVJZYlVlJZUlVkllUlVyWbJVfSWZJVcl/JVXJeSVVkl8lVUlslbJ/yafJ+Jpkn0mmJ8mlSfiaWSf
fJpeiWklZSfJqyfiarJ9JqUnyayfYmtSZkm4mZSbkmZSbyZVJtSZYm1JlUm5JlXJvJlkm8mXp/fJvf38mvybbJq1cm22yfJlyfSZ
cnyZZJ+JlpJmialJ8mVSfSZVSZUmpJlcmvJrJpkmiaSaiaVA
`,1384);
const plus=readRows(`
tZaaoqVqbVS1lp9SpWplctZafipWplZLWWn1KlamVUtZafkqVqZVUtZafypWplXLWWn0qVqZbLWWn2SpWplmLWWn8qVqZZS1lp9S
pWply1lp/KlamXLWWmWypWptVLWWmVSpWptS1lplXypWptstZaZoqVqby1lpmkqVqbotZaZmKlam5S1lpmkqVqbVLWWmfKlam6i1
lpmZ8qVqbb98tZaZ8qVqbVi1lpWsqVqV5LWWlV8qVqVlctZaVVUqVqVqLWWlVipWpWstZaVVYqVqVuLWWlb0qVqVny1lpWuKlalZ
8tZaVpKlalZUtZaVlSpWpWYtZaVlSpWpWVLWWlaSpWpWotZaVrKlalaS1lpXKlalZLWWlfKlalZYtZaVmypWpW1LWWlVUqVqVWLW
WlVKlalVLWWlVcqVqVVi1lpVypWpVly1lpVoqVqVaS1lpVkqVqVZLWWlWypWpVktZaVVUqVqVai1lpZ8qVqW1ctZaWbKlaltS1lp
eUqVqWXLWWl5KlallstZaXlKlallctZaXypWpZXLWWlp/KlaltstZaWUqVqWi1lpa8qVqWmy1lpaipWpaVLWWlKlalLWWlsqVqWl
LWWllipWpZZLWWlnypWpZly1lpZipWpZktZaWlKlalli1lpaSpWpZVLWWlrKlalmLWWltsqVqWV8tZaWypWpZstZaW1KlalmYtZa
W2ypWpZ/LWWlVSpWpbLWWlWUqVqWotZaVSpWpYtZa+KlaqrLWWvKlaqktZa9UqVqqYtZa/ypWquLWWvVKlaq8tZa9ipWqtS1lpla
ypWpWfLWWtXKlapeS1lrVSpWqXLWWtSpWqXLWWtVSpWqWUtZa1ipWqWS1lrUqVqli1lrXKlapaS1lrVipWqVbLWWtVKlapVUtZa1
ipWqVVLWWtVKlapWS1lrkqVqly1lrKlapS1lrmKlapZUtZa5sqVqlstZa6SpWqVYtZa6KlapVS1lrypWqUtZa9KlapYtZa9///Kl
apbp8tZa1KlapotZa1SpWqZi1lrWKlaplLWWtSpWqZLWWtfl/ypWqZ8tZa6YqVqm1LWWqypWqy1lqpKlari1lqrKlarlLWWpfKla
qVy1lqVsqVqqstZalVKlaqlLWWpZSpWqrLWWpVKlaq8tZalXKlaq1S1lqvSpWqny1lqvKlaqbLWWqKlaqS1lqpKlaqVS1lqlSpWq
mLWWqfKlaqZctZarypWqqLWUqVi1lqoqVqqS1lqlSpWqqLWWrUqVqpktZauSpWqli1lq1KlaqWLWWrypWqrLWWpbKlapZLWWpSpW
qUtZalUqVqlUtZalYqVqlZLWWp8qVqmXLWWplKlapotZamypWqaLWWpoqVqmVLWWpsqVqmS1lqVKlapi1lqVypWqZUtZapSpWqWy
1lqoqVqlVLWWqKlapUtZapkqVqlWLWWqSpWqVLWWqfKlapXy1lqvKlapstZar3ypWqa1ctZasqVqlS1lqypWqVy1lq1SpWqVy1lq
lKlapktZaqUqVqny1lqypWqbLWWripWqay1lq1KlapqLWWrUqVqmWLWWrV4qVqmfLWWrkqVqny1lq1SpWqfLWWltv/ypWq98tZaX
kqVqpYtZaVZKlarVLWWlVSpWq1S1lpVipWq5LWWlVcqVqvy1lpZsqVqqi1lpZSpWqotZaUqVqi1lpZSpWqstZaWKlaqy1lpVkqVq
pUtZaVXKlaqYtZaVcqVqqLWWlWSpWqpLWWlYqVqpS1lpWSpWqly1lpUqVqotZaV8qVqqy1lpfKlapXLWWlsqVqllLWWpipWrUtZa
pKlavy1lqpKlauUtZaqSpWrrLWWqSpWrlLWWqSpWrotZasqVq5LWWrypWrotZatSpWrqLWWqsqVq1i1lvXKlalfLWW19KlamfLWW
1ypWpktZbW8qVqZ8tZbUqVqZLWW1lKlamVi1ltZSpWpli1ltVSpWpmLWW1YqVqZstZbXKlamlS1ltSpWpi1ltYqVqaS1ltVKlams
tZbUqVqbLWW9Klali1lvUqVqWstZbypWpS1lubb/4qVqVeny1luipWpVS1lulKlalVS1luoqVqVZLWW55VKlaltstZbkqVqWy1lu
SpWpYtZblipWpaS1luZaKlalny1lulKlalstZbpKlalotZbmSpWpeLWW5UqVqXLWW1UqVqVktZbVUqVqVotZbWSpWpVstZbWSpWp
Vy1ltWKlalVy1ltVSpWpVi1ltsqVqVotZbXKlali1ltcqVqWUtZbWSpWpZUtZbVtsqVqW28tZbVKlali1ltVSpWpZi1ltXKlallS
1ltVypWpfLWW1VKlaly1ltXKlal5LWW29Klalny1lmWSpWlZi1lvYqVqtS1lvVKlari1lvkqVqtS1lvypWqy1lvVKlaqYtZb5cqV
qp8tZb1Klaqi1lvXKlaq1LWW+SpWqstZZVsqVpaS1llVVcqVpbbLWWVbb/ypWlvfLWWW9KlaWfS1llsqVpZktZZbKlaWbLWWW1Kl
aWVy1llrKlaWYtZZaUqVpZWLWWWkqVpZYtZZZsqVpZktZZZkqVpZotZZZSpWllLWWWypWlpS1llqKlaWpLWWWlKlaWmLWWWvSpWl
p8tZZZVKlaWotZZcqVpZLWWXypWllUtZZfypWllktZZeSpWlly1lln3/8qVpbnktZZffKlaWtXLWWVbb/ypWlWffLWWVZKlaVZLW
WVcqVpVktZZVUqVpVUtZZVSpWlVLWWVnypWlbWLWWV8qVpWWLWWVlKlaVotZZUqVpUtZZWSpWlZLWWVrKlaVmy1llbKlaVktZZVV
KlaVstZZVUqVpWktZZWipWlfLWWZmypWm2y1lmaKlabUtZZkqVpstZZmypWm8tZZllipWm2y1ln0qVply1ln0qVpli1lnypWmVS1
ln4qVplZLWWa8qVptctZZrKlabLWWaYqVptUtZZlUqVpqLWWZVKlaa8tZZr0qVpp8tZZoqVppLWWaYqVppktZZrKlaaktZZpSpWm
otZZvKlaaUtZZvfKlaatXLWWZSpWmUtZZlSpWmVLWWZ8qVpmbLWWZkqVpmS1lmYqVpmS1lmVSpWmaLWWaypWmVstZZpSpWmVUtZZ
pKlaZUtZZrKlaZpLWWbKlaZUtZZpKlaZi1lmvKlaZ8tZZsqVpmy1lm5KlaZmLWWb0qVpny1lm21/8qVpn3y1llVipWm1LWWVWKla
bktZZWypWmlS1llSpWmLWWVipWmstZZVSpWmlLWWVSpWmktZZVUqVpqS1llVcqVprUtZZVkqVprLWWVsqVpli1lpYqVpZUtZaVKl
aWS1lpVKlaWUtZaUqVpYtZaVSpWlotZaZSpWlmLWWmkqVpZYtZaZUqVpZYtZabKlaWi1lrXKlaVstZaypWlbLWWqKlaVVS1lqoqV
pVZLWWrKlaVWS1lqbKlaVvLWWpKlaVi1lqZKlaVmLWWipWlS1lqypWlYtZalipWlfLWWlUqVpVVLWWmipWlWUtZaZKlaVYtZaYqV
pVUtZaWypWlaLWWlVKlaVotZaVSpWlZLWWmypWlbLWWkqVpUtZaVypWlctZafKlaVrLWWmipWlfLWWmSpWlctZafp//KlaV55LWW
1SpWlotZa1SpWm1LWWuSpWm1LWWvKlaby1lrUqVppi1lrypWmktZa1ypWmstZa98qVprVy1lqUqVppLWWtSpWmXLWWqypWmotZbl
KlaVotZboqVpWUtZbnypWlfi1luipWlfLWW1UqVpWi1lttcqVpWny1ltZKlaV4tZbVKlaVy1ltsqVpXotZafKlaaXLWWlSpWmUtZ
aXKlaZktZa4qVp9LWWvKlafLWWmSpWmVLWWpipWn0tZalKlafS1lqipWny1lvipWm1LWW/Klaby1luipWm1LWW6f//ypWm98tZb1
Klaay1luSpWmotZbipWmstZbUqVppLWW1KlaaLWW9KlaZstZbipWmVLWW5KlaZktZbVKlaZYtZbbKlaZbLWW1SpWmbLWW1VSpWmf
LWW28qVpny1lvfypWn3y1lvypWny1luSpWny1lW2ypWuVVy1ltekqVp98tZbVKlafS1ltsqVp+i1lX0qVqbLWVcqVqVLWVfKlalc
tZV5Klali1lVfKla1YtZVXKla1ktZVWKla1S1lVYqVrUtZVVcqVrVy1lVVSpWtUtZVVSpWtctZVUqVrLWVVipWuS1lVVypWuktZV
VUqVrotZVVKla4tZVVcqVry1lWsqVqWS1lWfUqVqrUtZVmypWqstZVlSpWqstZVlSpWqUtZVlSpWqS1lWipWqy1lWlKlaqS1lWkq
VqotZVlKlastZVlypWrUtZVrKlavLWVakqVq1y1lW8qVq8tZVtSpWrotZVVSpWpi1lVZKlalktZVWKlaly1lVWKlalctZVVUqVqW
LWVWpKlany1lVlUqVqfLWVWUqVqZS1lVkqVqYtZVVUqVqotZVVSpWqS1lVWSpWqUtZVV5SpWqfLWVW2ypWq1ctZVbKlaotZVaypW
qstZVZKlaotZVZipWqUtZVbbKlatei1lVrKlatS1lX0qVpWi1lXypWlctZVipWlLWVbKlaWUtZVlKlaVS1lWSpWlS1lWVKlaVi1l
WipWlVLWVaypWlYtZVtsqVpVei1lm2ypW1V6LWWvKlbly1lqipW5VLWWrVypW5ei1lqSpW6y1lKlbLWWmSpW5UtZaUqVui1lpUqV
ulLWWnypW6rLWW8qVuS1mXKlZpctZl8qVmlS1mWipWaktZlsqVmpS1mWVKlZpi1mWKlZpLWZb0qVmny1mVZKlZqi1mVVKlZqi1mV
YqVmlS1mZSpWZi1mZkqVmZS1maKlZlUtZmkqVmWS1mZSpWZVLWZmSpWZWLWZlSpWZYtZmVypWZctZmfKlZl9LWZvKlZrLWbbKlZb
8tZtYqVltS1m1ypWW9LWbVKlZai1m1KlZay1m5KlZbLWboqVlpS1moqVlVLWalKlZVbLWaipWVVLWalSpWVVi1mrKlZVlLWa4qVl
VVLWa1KlZVXLWaypWVbLWaypWVZLWafKlZb8tZpKlZbLWaV6KlZbbLWaSpWWLWaVipWWlLWaWKlZaUtZpipWWVLWaSpWWS1mpSpW
Wy1mqSpWWotZqVKlZai1mrKlZZS1msqVli1mmSpWXktZpsqVl4tZpVKlZfLWaWKlZeS1mWSpWVYtZlKlZVLWZVkqVlVYtZlSpWVU
tZmUqVlctZmSpWVy1maSpWVotZmUqVlZS1mZUqVlaLWZkqVlbLWZtsqVlVX0tZmkqVlVUtZmipWVVLWZ8qVlbLWZZKlZZctZlipW
WUtZlVKlZaS1mVipWWktZlSpWWLWZVUqVllS1mVkqVlli1mVKlZZLWZtWipWW2y1maSpWWy1mZeipWW2y1maKlZay1mVipWXy1mV
KlZctZlcqVly1mZSpWWVLWZ+kqVlp8tZn8qVlrLWZsqVl8tZmkqVl5LWZlKlZfLWZmKlZeS1lZaKlbbLWZ9KlZfS1mfKlZei1m2y
pWtctZtsqVrly1m1SpWvLWbKlay1m8qVrLWb0qVry1m22ypWptvLWbbKlal8tZuSpWpktaqKlVlUtapSpVZctam29//KlVn98tal
SpVZstbbKlW1ctbbKlW1y1qWKlVlstbbKlW5i1tsqVb4tbbbypVvfLW1cqVbVS1tWKlW1LW1VKlW1LW1ZKlW5LW1VypVuS1tYqVb
UtbWSpVtS1tSpVstbWUqVbktbXKlWy1tcqVb8tbb0qVatS1ttsqVarVLW1VKlWmLW1SpVpS1taypVp8tbWSpVpktbWipVpVLW1Uq
Vai1ukqVbVLW6ypVtUtbpKlW4tbpKlW8tbWSpVrLW1ypVrLW5VKlW5LW5UqVby1uZKlW8tbp8qVafy1ukqVaYtbpKlWlS1uipVpS
1pSpVWLWqUqVVZi1qpKlVWYtaipVVLWqypVVstalypVVktalipVVlLWpYqVVaS1qsqVVVLWqSpVVYtaipVVS1qrKlVVy1qUqVVVS
1qVSpVVVi1qZKlVVYtalYqVVWUtakqVVUtasqVVstavKlVaS1qlKlVbLWrKlVZS1qsqVVpS1qkqVVlS1qlKlVZi1ripVVVLWuUqV
VWy1rKlVVLWtXKlVVXLWtUqVVWLWtUqVVXLWp8qVVmstalypVXy1r3ypVW28ta/KlVb0ta6KlVby1rKlVS1rUqVVpLWuSpVWYta1
KlVZS1rUqVVmLWn8qVbbLWn0qVbXLWn3ypVufS1pnypVtVy1plKlW1LWmUqVbi1pKlWy1psqVbLWm28qVb3y1p8qVaotaV9KlW2y
1pWKlW1LWlSpVstaaKlWrLWmypVqLWmypVry1pX3ypVptvLWlYqVaVLWlVKlWlLWlYqVaktaWSpVpi1pZKlWlLWlKlWi1p8qVZvL
WmKlWVLWmfKlWb0taZUqVZotaSpVktaZoqVZ8taVkqVZXLWlKlWUtamKlW1LWpKlWy1qypVotapKlWotarKlWotamSpVpi1qVKlW
otakqVaLWpkqVay1qypVlktatSpVlXLWqypVli1qoqVZVS1rXKlWrLWtcqVay1qoqVZpLWmYqVeUtaaKlXktaSpVy1psqVeLWlUq
VfS1pVypV/LWlZ8qVetXLWln8qVf3y1pbKlXktZZXKlVbLWWVKlVaLWWZKlVZi1lrKlVaLWWipVWUtZZKlVctZZYqVV8tZVKlVVL
WVlKlVXLWVKlVUtZWSpVVstZlKlVy1mVKlVy1mbKlV6S1mypVay1mipVZS1mkqVWstZpSpVai1moqVWlLWZSpVZS1mSpVZLWZoqV
WVS1mVKlVotZmKlVrLWZXoqVW2y1mbKlVstZnypVb0tZsqVVbLWbUqVVVi1moqVVZS1mkqVVVLWaipVVXLWaKlVVLWfKlVpLWfKl
VstZmKlVWy1lsqVaLWWfKlWX0tZZipVlstZZKlWVLWWkqVZYtZbKlWUtZUqVbLWVUqVaLWVipVpLWVKlWLWVypVpS1lVypVli1lU
qVZLWVVKlWYtZWKlWVLWVsqVZstZXKlWVy1lcqVZstZuKlW1LWbypVvLWaipVtS1msqVby1mX8qVbbLWaUqVai1mlKlWstZlypVp
LWVkqVfS1laKlXlLWV98qVeeXLWVypVy1mkqVZktZlKlWVLWZkqVZYtZ8qVaYtZ8qVai1maypVny1558qVufS1m4qVfS1mypV5LW
aKlXy1moqVeUtZlKlXy1mWKlXlLWZipV5LWZ8qVeXLVeUqX5LVcqX8tZ9KlX0tZ9kqVefLWfypV6S1XypeVLVcqXktV8qXrLVfyp
ektbbKltVUtbVKltS1tubKluny1tUqW4tbVypb8tbkqW1y1sqWy1uSpbktbypbktbypby1/SpVfLW1cqWny1tUqWmLW2ypaWy1tV
KlpYtbkqWmS1uipaVS1tYqWqS1tSpaktbipastbXKlrUtbkqWpLWypay1vypa8tb1KlrUtakqW4ta1KltctaypbLWlipaZLWlSpa
UtaaKlqktbVKlly1tsqWWstbpKll4tbp8qWWfy1qypapLWsqWly1+KlWVLXypVkteWKlW1LXlSpVpS15SpVrLXoqVaS1+KlXy1/S
pV/LXpKlWUteKlWS16WypVny158qVf0teSpVy15SpVy16KlXy1ypVy1qKllS1pipZlLWSpbLWVypaVy29Sq1ctvSq1UtvSq1i29K
rXLbpKrVi25Sq1i25eKrXpLbXKrVy21iq1VLbVSq1UttVKrWLb1KrmLboquktuSq5Lbiq5LbXKrpLbUquLblKr4tuUqvS26fKr38
ttcqv0ttSq8ttSq9LbbKr5S22yq9ktaVSpfi1p8qXmy1pipeUtarKl/LWpKl/LWrypefLWpKl5LX1ypbbLX4qW1LX1KlvLX8qW8t
eYqW1S15KlstvYqp8tfypaVLblSqny28qpi25KqZS25SqmktukqpsttSqmS21KqYtuSqlUtuSqlstsqpS25Sqly21SqlVLbUqpYt
tUqpZLb3yqrVy2/KqstvKqrLbyqpS26Sqqy24qqUttXKqvS222yqqfy28qrLb0qrVLboqrktuiqtS21Kq8ttUqri22yqukn9iVW1
S198qX2YtfipfS1/Kl/LXypeS15UqX4teKl8teUqXkteipeUtekqXolbVJflSVtVJfmJW5SX6iffJVV5S6fKn+Lpn8qf3y6fKn2S
6YqfLpoqfVLptcqffLpVSp/LpXKn0tvSqXi2/KpfLboql5LbyqWS21SqXLbiqWUtsqli228qlny21SqWi22yqW8tvKpVUtuSqVVL
blKpVYttUqlWS2yqVi21yqVsttSqVkttSqVy22yqV6J+XJVVrLV4qtUtXoqtZLV9KrWLbyqbLbKpstteiqbbLbpKprLbUqmi255c
qmbbLbliqZ8ttSqZi21aKpny29Kp9Lbkqny1aiq5LbVKp8tW2yq5uLVsqvLV8qpstXiqlUtXkqpZLVXKrUtVZKrWLVW298qten8t
VVKrUtVSqy1VsquS1VsqvLVVcqvLVsqpUtWZKqlLVlSqpS1aKqstWkqqi1ZYqrUtWsqrLVpSqtS1VUqpktVZKqWLVVSqlS1VVKqW
LVayqny1Wiqmy1WSqmy1VSqotVUqqS1VVKq4tVXKqy1WUqqi1WUqqUtVsqrLVZSquLV8qlctWlKpaLVlKpVLVmKpWS1aKpVS1Yql
S1bKpUtWyqVy1Z/KptstWbKpvLVlSqaS1ZSqaLVkqmS1tsqq1ctayqlLWkqqy1pSqqLWpKqrLWZKqYtZkqpUtZSqotZUqqLWYqqy
1lUqri5kqaLmVKmmLmyptS55KmuLnkqasulKlWLqUqVWLqSpVVLqypVi6ypVUuvfKlW28uuKlWUusqVcumSpbLptvKlvfLpKli6V
SpaS6UqWi6ZKlmLqSpbLqSpaS6nypa1S6ypYumKl8ukqXLlKlUuVkqVXLmSpXLmkqVouZKlZLmSpWLmfXKlbbLmKlVLnkqVqLmUq
VVLlKli5ZKllLlkqWYuVkqWkuVUqWUuVipZS5UqWS5sqWy5ipbLmXKltS5rKlrLlZKl8uVypcufKlpLnkqWsufSpZcubKl5LkqXL
mZKl/L1SpoufKl8ueUqXovVkqbi98qa8vbKmy9kqbL3ypvi9/Sptsv98qVtvL9KlVL+SpVYvoqVlLp8qtcun9Uquny6WKrUulSq8
upSq1LqSq4usqsulSqlS6ZKqkurKqUupKqXLrUqpcusqousqrLp8ql/LpUqly9VypbL1UqWi9SpZL2UqWy9cqX0vWSpeL1UqXL33
8qWffL2ypcvZKly98qXoueSqlYufKqsuVyqWS5cqmLlKpLliqZLlXKplLmKpUuZKpUunyr6S6Uq9Lqyr0ukq4v2KrUv1Krkv8qvL
5iq1L5Sq4vpKri/KqL5KqUvXiq6S8qL6SqsvXKqS9VKqYvWKqkvZSqmL5UqlcvnlyqbbL5iqZS+ZKp8vUqlS9sqli9iqVS9UqmL2
KpsvZKplL2Yqny/Sr0vyry/SrlL8qy+Uq5L6KuUvyrVL5KtS9sq9L1Sri9kq5L1irVS9Uq1S9sq1S98q1VymbK6ymVK6KZiuVKZK
5KZSuUprK6UpqK6ymkroporlKaiubKZivUplivkplUr1KZVK9imsr8ppSv0ppSvimivS2yl6Lb0pfy2228pfffKVZK1yltsrV6Sl
srVKWsrVillcrVy1cpctUpctWSl8tVSl5LVVKXy1XKXy2ylpS1KXLbUpbUtXKWVy1ZKWVLVVKWbLVVKWVLVylpS1aKWlLVVKWota
KWVS1lKWWLWylrLUpYtZSlqLWyltS1yli2ylVUtspVZLVylXLVKVctVcpVy2ylbLbUpWstspWYtVSlVUtaKVZS1kpVi1ilVS1ylW
y6illS6yllLpSlqLrKWi5KWS5illS5VKWouYpay5W28pbbbLkpbLn8pbbL8pZLpSlXLpKVYuspVi6KVVLopVS+rKW2y9SlsvSlsu
KVLopWS5SlbL8pVy/SlWileKrUpWSqylbKrylSqKbUq1YpWSqVylSqSlUqlKWsqvKWUqvKV8q/KVyrKVKsq1KmVKtSppKsqbKpSp
mKqSpmKipKrKmyqSpXKpSpWKqKlVKmKmSpKkqfKmsqVKlSpcqWKlSpbKtSqlKvKqKsqlKqKqSqYqlSqiqVKrKpKlSqkrypVK6KlV
K5KlitSpVK1ypYrUqXKlUq1KmSrivyq8r8qrKyorkqlytSqitcqlK9KvK9KtSmSlVKaSlWKaKVVKbylVcpbKWSlkpZKUpSlyllKX
KWKVUpVspVKVSlVKVUpXKVlKVilZKWKVUpZ8pVeinymlyn3ymtXKZSm8p8plspoppA
`,1375);

function checkBoth(rows,limit) {
 assert(Array.isArray(rows)&&rows.length===2&&rows.every(xs=>Array.isArray(xs)&&xs.length>1),
   "invalid paired seed data");
 return {bulk:certifyBulk(),bands:[certifyBand(rows[0],-1,limit),certifyBand(rows[1],1,limit)]};
}
if(require.main===module){
 const fs=require("node:fs"),zlib=require("node:zlib");
 if(process.argv.length===2) console.log(JSON.stringify(checkBoth([minus,plus],10109n),null,2));
 else if(process.argv.length===3 && process.argv[2]==="--refined"){
  const loaded=JSON.parse(zlib.gunzipSync(fs.readFileSync(__dirname+"/relative-mesh-refined.json.gz")));
  console.log(JSON.stringify(checkBoth(loaded,10032n),null,2));
 } else throw Error("usage: node relative-mesh.cjs [--refined]");
}
module.exports={P,Q,U,V,leftGuard,rightGuard,legal,certifyBand,minus,plus};
