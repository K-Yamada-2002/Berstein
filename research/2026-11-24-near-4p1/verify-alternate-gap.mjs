// Independent verification of the maximal rooted gap containing q=41/10.
import {readFileSync} from 'node:fs';
const read=x=>JSON.parse(readFileSync(x));
const R0=read(process.argv[2]??'necessary-complete.json');
const cert=read('alternate-gap.json'), caps=read('alternate-gap-caps.json');
const R=[...new Set([...R0,...cert.bans])], q=[41n,10n];
const A='1212312123122', B='2123313312121';
const J=[[2637n,10000n],[7914n,10000n]];
const rev=s=>[...s].reverse().join('');
const plus=([a,b],[c,d])=>[a*d+b*c,b*d];
const sub=(a,[b,c])=>plus(a,[-b,c]);
const cmp=([a,b],[c,d])=>a*d-b*c;
const width=([a,b])=>sub(b,a);
const part=(w,x)=>[...w].reverse().reduce(([a,b],d)=>[b,a+BigInt(d)*b],x);
const hull=w=>J.map((_,i)=>part(w,J[(w.length%2)^i]));
const central=(l,r,i)=>plus([3n,1n],plus(hull(l)[i],hull(r)[i]));
const legal=w=>R.every(r=>!w.includes(r));
if(R.length!==51 || !R.every(w=>R.includes(rev(w))&&w.length<=12))throw Error('bad ban set');
for(const w of R){
 let ok=false;
 for(let k=0;k<w.length;k++)if(w[k]==='3'&&cmp(central(rev(w.slice(0,k)),w.slice(k+1),0),[4100000001n,1000000000n])>0n)ok=true;
 if(!ok)throw Error('rule not necessary '+w);
}
for(const d of '123'){
 const B0=hull(d);
 if(cmp(J[0],B0[0])>0n||cmp(B0[1],J[1])>0n)throw Error('tail box not invariant');
}
const P=[...new Set(R.flatMap(w=>[...w].map((_,i)=>w.slice(0,i))))].sort((a,b)=>b.length-a.length);
const ctx=w=>P.find(x=>w.endsWith(x));
let E=new Map(P.map(s=>[s,[...'123'].flatMap(d=>legal(s+d)?[[d,ctx(s+d)]]:[])]));
for(;;){
 const B0=new Map([...E].map(([s,row])=>[s,row.filter(([_,j])=>E.has(j))]).filter(([_,row])=>row.length));
 if(B0.size===E.size && [...B0].every(([s,row])=>row.length===E.get(s).length)){E=B0;break;}
 E=B0;
}
function extreme(w,k){
 let s=ctx(w),which=k!==(w.length%2!==0),out='';
 // which=false -> the smallest CF tail, since first digit is chosen largest.
 const set=new Map();
 for(;;){
  const mark=s+':'+which;
  if(set.has(mark)){
   const n=set.get(mark);return [w+out.slice(0,n),out.slice(n)];
  }
  set.set(mark,out.length);
  const row=E.get(s),[d,j]=which?row[0]:row.at(-1);
  s=j;out+=d;which=!which;
 }
}
const body=(a,n)=>(a[0]+a[1].repeat(n+1)).slice(0,n);
const same=(a,b)=>{
 const n=Math.max(a[0].length,b[0].length)+a[1].length*b[1].length;
 return body(a,n)===body(b,n);
};
const endpoint=(l,r)=>[0,1].map(i=>central(body(l,100),body(r,100),i));
const Q=[cert.left_endpoint,cert.right_endpoint];
for(const [l,r] of Q)if(!l[0].startsWith(A)||!r[0].startsWith(B)||!l[1]||!r[1])throw Error('bad root witness');
const H=Q.map(([l,r])=>endpoint(l,r));
if(cmp(H[0][1],q)>=0n || cmp(q,H[1][0])>=0n)throw Error('endpoints not bracketing q');
const stack=[[A,B]];
let visited=0, lo=0,hi=0;
while(stack.length){
 const [l,r]=stack.pop();visited++;
 const a=extreme(l,false),b=extreme(l,true),c=extreme(r,false),d=extreme(r,true);
 const top=endpoint(b,d),bot=endpoint(a,c);
 if(cmp(top[1],q)<0n){
  if(same(b,Q[0][0]) && same(d,Q[0][1]))lo++;
  else if(cmp(top[1],H[0][0])>=0n)throw Error('lower side not bounded');
 }else if(cmp(q,bot[0])<0n){
  if(same(a,Q[1][0]) && same(c,Q[1][1]))hi++;
  else if(cmp(H[1][1],bot[0])>=0n)throw Error('upper side not bounded');
 }else{
  const L=[hull(body(a,100))[0],hull(body(b,100))[1]];
  const V=[hull(body(c,100))[0],hull(body(d,100))[1]];
  if(cmp(width(L),width(V))>=0n)for(const [z] of E.get(ctx(l)))stack.push([l+z,r]);
  else for(const [z] of E.get(ctx(r)))stack.push([l,r+z]);
 }
 if(visited>10000)throw Error('prefix partition incomplete');
}
if(visited!==10||lo!==1||hi!==1)throw Error('wrong extremum census');
for(let id=0;id<2;id++){
 const [l,r]=Q[id],d=7;
 const u=body(l,l[0].length+2*d+l[1].length+1),v=body(r,r[0].length+2*d+r[1].length+1);
 const w=rev(u)+'3'+v;
 for(let k=d;k<w.length-d;k++)if(w[k]==='3'&&k!==u.length){
  if(cmp(central(rev(w.slice(k-d,k)),w.slice(k+1,k+d+1),1),[40999n,10000n])>=0n)throw Error('noncentral dominance');
 }
 const routes=caps[id?'right_endpoint':'left_endpoint'];
 for(let i=0;i<2;i++){
  const arm=Q[id][i], [phase,cap]=routes[i];
  let state=(arm[1].repeat(32)).slice(phase,phase+14);
  for(const c of cap+'2'.repeat(14)){
   const s=state+c;
   if(s[7]==='3'&&cmp(central(rev(s.slice(0,7)),s.slice(8),1),[40999n,10000n])>=0n)throw Error('invalid graft');
   state=s.slice(1);
  }
  if(state!=='2'.repeat(14))throw Error('does not reach all-2');
 }
 const [p,b]=H[id],scale=10n**24n;
 console.log(JSON.stringify({side:id?'right':'left',lower:String(p[0]*scale/p[1]),
   upper:String((b[0]*scale+b[1]-1n)/b[1]),visited,capAudited:true}));
}
