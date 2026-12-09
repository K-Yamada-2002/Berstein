import fs from 'node:fs';
import assert from 'node:assert/strict';
// Independent dyadic replay, using raw digit strings rather than cached Fraction maps.
const file=process.argv[2]||'certificate.json';
const C=JSON.parse(fs.readFileSync(file,'utf8'));
const S=1n<<270n, SS=S*S, J=[5n*S/19n,(19n*S+23n)/24n], DIG='123';
const rev=s=>[...s].reverse().join('');
const dec=s=>{
 const [a,b='']=s.split('.');
 return [BigInt(a+b),10n**BigInt(b.length)];
};
const compare=(x,[a,b])=>x*b-a*S;
const max=(a,b)=>a>b?a:b;
const min=(a,b)=>a<b?a:b;
function bound(word){
 let [l,h]=J;
 for(let j=word.length-1;j>=0;--j){
  const z=BigInt(word[j])*S;
  [l,h]=[SS/(z+h),(SS+z+l-1n)/(z+l)];
 }
 return [l,h];
}
assert([...DIG].every(d=>bound(d)[0]>=J[0]-1n&&bound(d)[1]<=J[1]+1n));
assert(bound('1')[0]>bound('2')[1]&&bound('2')[0]>bound('3')[1]);
function local(w,j,r){
 const l=bound(rev(w.slice(r===undefined?0:j-r,j)));
 const h=bound(w.slice(j+1,r===undefined?undefined:j+1+r));
 const z=BigInt(w[j])*S;
 return [z+l[0]+h[0],z+l[1]+h[1]];
}
function prefixes(lo,hi,depth){
 let W=['3'],counts=[];
 const A=dec(lo),B=dec(hi), l=A[0]*S/A[1],h=(B[0]*S+B[1]-1n)/B[1];
 for(let j=1;j<=depth&&W.length;j++){
  const V=[];
  for(const w of W)for(const x of DIG)for(const y of DIG){
   const z=x+w+y,[L,H]=local(z,j),cap=min(h,H);
   if(cap<max(l,L))continue;
   if([...z].some((d,i)=>i!==j&&d==='3'&&local(z,i)[0]>cap))continue;
   V.push(z);
  }
  W=V;counts.push(W.length);
  assert(W.length<20000,'audit resource guard: not a closed proof');
 }
 return [W,counts];
}
const expand=([u,v],n)=>(u+v.repeat(Math.ceil(n/v.length))).slice(0,n);
const eq=(a,b)=>{
 const n=Math.max(a[0].length,b[0].length)+a[1].length*b[1].length;
 return expand(a,n)===expand(b,n);
};
function value(A){
 const x=expand(A[0],112),y=expand(A[1],112);
 return local(rev(x)+'3'+y,x.length);
}
function checkSide({collar,arms,bans},ismax){
 const [lo,hi]=collar, lower=dec(lo),upper=dec(hi);
 assert.equal(new Set(bans).size,bans.length);
 const B=new Set(bans);
 for(const w of B){
  assert(/^[123]+$/.test(w)&&B.has(rev(w))&&w.length%2===1&&w[(w.length-1)/2]==='3');
  assert(compare(local(w,(w.length-1)/2)[0],upper)>0,'forbidden is necessary');
 }
 const good=w=>!bans.some(x=>w.includes(x));
 const states=[...new Set(['',...bans.flatMap(w=>Array.from({length:w.length},(_,i)=>w.slice(0,i)))])].filter(good);
 states.sort((a,b)=>b.length-a.length||a.localeCompare(b));
 const ctx=w=>states.find(s=>w.endsWith(s));
 const transitions=new Map(states.map(p=>[p,new Map([...DIG].flatMap(d=>good(p+d)?[[d,ctx(p+d)]]:[]))]));
 let live=new Set(states);
 while(true){
  const V=new Set([...live].filter(p=>[...transitions.get(p).values()].some(q=>live.has(q))));
  if(V.size===live.size)break;
  live=V;
 }
 function extremal(w){
  let p=ctx(w), high=ismax!==(w.length%2===1);
  const seen=new Map();
  while(true){
   const k=p+'/'+Number(high);
   if(seen.has(k)){const i=seen.get(k);return [w.slice(0,i),w.slice(i)];}
   seen.set(k,w.length);
   const e=transitions.get(p),d=[...(high?DIG:'321')].find(t=>live.has(e.get(t)));
   assert(d);
   w+=d;p=e.get(d);high=!high;
  }
 }
 assert(arms.length===2&&arms.every(([u,v])=>/^[123]*$/.test(u)&&/^[123]+$/.test(v)));
 const v=value(arms);
 assert(compare(v[0],lower)>0&&compare(v[1],upper)<0);
 const [W,counts]=prefixes(lo,hi,24);
 let tied=0,total=0;
 for(const w of W){
  const x=rev(w.slice(0,24)),y=w.slice(25);
  if(!good(w)||!live.has(ctx(x))||!live.has(ctx(y)))continue;
  const x1=extremal(x),y1=extremal(y);
  total++;
  if(eq(x1,arms[0])&&eq(y1,arms[1])||eq(x1,arms[1])&&eq(y1,arms[0])){tied++;continue;}
  const z=value([x1,y1]);
  assert(ismax?z[1]<v[0]:z[0]>v[1],'strict comparison of extremal pairs');
 }
 assert(tied>0);
 const R=42,N=R+Math.max(...arms.map(([u,p])=>u.length+p.length));
 const x=expand(arms[0],N+R+1),y=expand(arms[1],N+R+1),w=rev(x)+'3'+y,c=x.length;
 for(let k=c-N;k<=c+N;k++)if(k!==c)assert(local(w,k,R)[1]<v[0],'noncentral height');
 const phase=arms.map(([a,b])=>{
  const out=[];
  for(let k=0;k<b.length;k++){
   const p=a+b.repeat(2*R)+b.slice(0,k),q=p+'2'.repeat(2*R);
   if(Array.from({length:2*R},(_,i)=>p.length-R+i).every(j=>local(q,j,R)[1]<v[0]))out.push(k);
  }
  assert(out.length,'no safe Lagrange separator');
  return out;
 });
 return {retained:counts.at(-1),compared:total,tied,bans:B.size,seams:phase};
}
let previous=[18n,5n];
for(const {name,left,right} of C){
 for(const v of [...left.collar,...right.collar]){
  const [n,d]=dec(v);
  assert(n*previous[1]>d*previous[0]&&n*5n<22n*d);
  previous=[n,d];
 }
 const [M,counts]=prefixes(left.collar[1],right.collar[0],46);
 assert.equal(M.length,0,'the rational interior was not excluded');
 const P=checkSide(left,true),Q=checkSide(right,false);
 console.log(JSON.stringify({name,exhausted_at:counts.length,left:P,right:Q}));
}
assert(C.length===5);
