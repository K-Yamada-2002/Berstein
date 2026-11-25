import { performance } from 'node:perf_hooks'
import { writeFileSync, readFileSync } from 'node:fs'
const digits=Number(process.env.PRECISION??28); const D = 10n**BigInt(digits), Z=3n*D, base=41n*D/10n, Js=[[2637n,10000n],[7914n,10000n]];
const rules=process.env.RULES_FILE?JSON.parse(readFileSync(process.env.RULES_FILE)):['131','2313','3132','23121','12132','22312','21322',...(process.env.WORDS==='9'?['21323','32312']:['323'])];
const allowed=(s)=>!rules.some(w=>s.includes(w)), digit='123';
const states=[...new Set(rules.flatMap(w=>[...w].map((_,i)=>w.slice(0,i))))].sort((a,b)=>b.length-a.length);
const id=w=>states.findIndex(s=>w.endsWith(s));
const tr=states.map(s=>[...digit].map(x=>allowed(s+x)?id(s+x):-1));
const cmp=([p,q],[r,s])=>p*s-r*q;
const shift=([a,b,c,d],x)=>[b,a+b*BigInt(x),d,c+d*BigInt(x)];
const M=w=>[...w].reduce(shift,[1n,0n,0n,1n]);
const v=([a,b,c,d],[x,y])=>[a*x+b*y,c*x+d*y];
const I=w=>{const z=Js.map(x=>v(M(w),x));return cmp(...z)>0n?z.reverse():z};
const dec=x=>(x<0n?'-':'')+(x<0n?-x:x).toString().padStart(digits+1,'0').replace(new RegExp('(.'+'{'+digits+'})$'),'.$1')
const fl=([p,q])=>p*D/q, ce=([p,q])=>(p*D+q-1n)/q;
const env=(s,lo)=>{
 let w='';
 for(let j=0;j<52;j++){
  let k=lo===(j%2===0)?tr[s].findLastIndex(i=>i!==-1):tr[s].findIndex(i=>i!==-1);
  if(k===-1)throw Error('dead');
  w+=digit[k];s=tr[s][k];
 }return I(w)
}
const ext=states.map((_,i)=>[env(i,true),env(i,false)]);
function arm(m,s,par,w) {
 const low=ext[s][par].map(t=>v(m,t)), high=ext[s][1-par].map(t=>v(m,t));
 if(par){low.reverse();high.reverse();}
 const al=fl(low[0]),au=ce(low[1]),bl=fl(high[0]),bu=ce(high[1]);
 return {m,s,par,w,al,au,bl,bu};
}
const rootArm=w=>arm(M(w),id(w),w.length%2,w)
const kid=a=>a.k??=tr[a.s].flatMap((n,d)=>n<0?[]:[arm(shift(a.m,digit[d]),n,1-a.par,a.w+digit[d])]);
const roots=[
 ['1211','2111'],['1212','2122'],['12123121231211','2123313312111'],['1212312123122','2123313312121']
];
const radius=BigInt(process.argv[2]??'10000000000000000');
const kmax=Number(process.argv[3]??16), cap=Number(process.argv[4]??1000000);
const sel=process.argv[5]??'012';
const offset=BigInt(process.argv[6]??'0');
const lo=base+offset-radius,hi=base+offset+radius;
function hull([a,b]){return [Z+a.al+b.al,Z+a.bu+b.bu];}
function score([a,b]){return [Z+a.au+b.au,Z+a.bl+b.bl];}
function split(a,b,mode=0){
 if(mode===2)return kid(a).flatMap(l=>kid(b).map(r=>[l,r]));
 return mode===1?kid(b).map(x=>[a,x]):kid(a).map(x=>[x,b]);
}
function union(xs,lo,hi){
 xs=xs.map(([l,h])=>[l>lo?l:lo,h<hi?h:hi]).filter(([l,h])=>l<=h).sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);
 const gaps=[]; let end=lo;
 for(const [a,b] of xs){if(a>end)gaps.push([end,a]);if(b>end)end=b;}
 if(end<hi)gaps.push([end,hi]);
 return gaps
}
const proj=(rs)=>roots.filter((_,i)=>rs.includes(String(i))).map(p=>p.map(rootArm));
if(process.argv[7]==='stats'){
 let f=proj(sel), seen=new Map(), ratios=[], total=0;
 const stops=Number(process.argv[8]??'5'), mult=Number(process.argv[9]??'1.02');
 const step=Math.log(mult);
 for(let d=0;d<=kmax;d++){
  let overlap=0, size=0;
  const level=new Map();
  const push=(a,b)=>{
    if(a.w.length<stops||b.w.length<stops)return;
    const spanA=a.bu-a.al, spanB=b.bu-b.al;
    const r=Math.floor(Math.log(Number(spanB)/Number(spanA))/step),
      k=[a.w.slice(-stops),b.w.slice(-stops),a.par,b.par,r].join('/');
    const [l,h]=hull([a,b]);
    if(l>=h)return;
    // Record the target centre in the true sum's own coordinates (display-only).
    const tau=Number((lo+hi)/2n-l)/Number(h-l);
    if(seen.has(k))overlap++;
    if(!level.has(k))level.set(k,[]);
    level.get(k).push(tau);
  };
  for(const [a,b] of f)push(a,b);
  for(const [k,v] of level){
   if(!seen.has(k))seen.set(k,[]);
   seen.get(k).push(...v);size+=v.length;
  }
  const repeated=[...seen.values()].filter(x=>x.length>1);
  const almost=repeated.filter(x=>x.length>1&&Math.min(...x)>=0.02&&Math.max(...x)<=0.98);
  console.log(JSON.stringify({d,count:f.length,geo:level.size,matchedPrev:overlap,seen:seen.size,repeated:repeated.length,almost:almost.length}));
  if(f.length>cap||d===kmax)break;
  f=f.flatMap(([a,b])=>split(a,b,a.bu-a.al>=b.bu-b.al?0:1))
     .filter(p=>{const [l,h]=hull(p);return l<=hi&&lo<=h});
 }
 if(process.argv[10]){
  const f=[...seen].map(([k,z])=>k.replaceAll('/',' ')+' '+z.length);
  writeFileSync(process.argv[10],f.join('\n')+'\n');
 }

} else if(process.argv[7]==='generate'){
 let f=proj(sel);const bySize=(a,b)=>a.bu-a.al>=b.bu-b.al?0:1;
 for(let d=0;d<=kmax;d++){
  const g=union(f.map(hull),lo,hi);
  console.log(JSON.stringify({d,count:f.length,holes:g.length,largest:g.sort((a,b)=>a[1]-a[0]>b[1]-b[0]?-1:1).slice(0,3).map(x=>x.map(dec))}));
  if(f.length>cap||d===kmax)break;
  f=f.flatMap(([a,b])=>split(a,b,bySize(a,b))).filter(p=>{const [l,h]=hull(p);return l<=hi&&lo<=h});
 }
} else {
 const t0=performance.now();
 let memo=new Map();
 let calls=0;let leaves=0, none=0, multi=0, choose=[0,0,0];
 let diag={};
 // Returns rigorous INNER hull implications, CONDITIONAL on all depth-d
 // leaves satisfying their entire true hull. No unverified closure claim.
 function get(a,b,d){
  const [L,H]=hull([a,b]);
  if(H<lo||L>hi)return [];
  const ab=a.w+'/'+b.w+'@'+d;
  if(memo.has(ab))return memo.get(ab);
  if(++calls>cap)throw Error('key cap');
  const s=score([a,b]); const l=s[0]>lo?s[0]:lo,h=s[1]<hi?s[1]:hi;
  if(l>h)return [];
  if(!d){leaves++;return [[l,h]];}
  let got0=null,got1=null;
  for(const mode of (a.bu-a.al>=b.bu-b.al?[0,1]:[1,0])){
   const ch=split(a,b,mode).filter(p=>{const [l,h]=hull(p);return l<=hi&&lo<=h});
   const g=union(ch.map(score),l,h);
   if(g.length)continue;
   if(mode===0)got0=ch;else got1=ch;
  }
  if(!got0&&!got1)none++; if(got0&&got1)multi++;
  function coverUnion(xs){
   const o=[];
   for(const r of xs.sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0)){
    if(o.length&&r[0]<=o.at(-1)[1])o.at(-1)[1]=r[1]>o.at(-1)[1]?r[1]:o.at(-1)[1];
    else o.push(r.slice());
   }return o
  }
  // Union every legal single-digit split regardless of whether either
  // one already covers the current pair's full target. Different branches
  // may supply different subintervals; the disjunction is reversible.
  let child=[];
  for(const mode of [0,1]){
    const ch=mode===0?got0:got1;
    const ap=ch??split(a,b,mode);
    const rr=coverUnion(ap.flatMap(([l,r])=>get(l,r,d-1)));
    if(!union(rr,l,h).length){child=rr;choose[mode]++;break;}
    child.push(...rr);
  }
  const out=coverUnion(child);
  memo.set(ab,out);
  return out
 }
 for(let d=0;d<=kmax;d++){
   memo=new Map();calls=0;leaves=0;none=0;multi=0;choose=[0,0,0];
   const t=performance.now();
   try{
    const f=proj(sel).flatMap(([a,b])=>get(a,b,d));
    const g=union(f,lo,hi);
    console.log(JSON.stringify({d,counts:{calls,leaves,none,multi,choose},ms:Math.round(performance.now()-t),holes:g.length,largest:g.sort((a,b)=>a[1]-a[0]>b[1]-b[0]?-1:1).slice(0,3).map(x=>x.map(dec))}));
   }catch(e){
    if(String(e)!=='Error: key cap')throw e;
    console.log(JSON.stringify({d,calls,truncated:true,ms:Math.round(performance.now()-t)}));break;
   }
 }
 console.error('elapsed_ms '+Math.round(performance.now()-t0))
}
