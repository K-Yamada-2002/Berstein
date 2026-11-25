// Independent integer-lower-bound guard for perturbed centered witnesses.
import {readFileSync} from 'node:fs';
const rules=JSON.parse(readFileSync('necessary-complete.json'));
const rows=JSON.parse(readFileSync(process.argv[2]));
const nds=[8,10,12,14,16,18,20,24,28,32,36,40];
const expected=[null,null,15,16,19,22,22,26,29,34,37,40];
const den=10n**60n;
const J=[[2637n,10000n],[7914n,10000n]];
const target=41n;
const abs=v=>v<0n?-v:v;
const sign=v=>v<0n?-1n:v===0n?0n:1n;
const norm=m=>m.map(x=>x*sign(m.find(y=>y!==0n)));
const cmp=([a,b],[c,d])=>a*d-b*c;
const min=(a,b)=>cmp(a,b)<0n?a:b;
const max=(a,b)=>cmp(a,b)>0n?a:b;
const plus=([a,b],[c,d])=>[a*d+b*c,b*d];
const rev=w=>[...w].reverse().join('');
const L=w=>!rules.some(b=>w.includes(b));
const S=[...new Set(['',...rules.flatMap(w=>[...w].map((_,i)=>w.slice(0,i)))])].sort((a,b)=>b.length-a.length);
const id=w=>S.findIndex(s=>w.endsWith(s));
let E=S.map(s=>[...'123'].flatMap(d=>L(s+d)?[[d,id(s+d)]]:[])), live=E.map(()=>true);
for(;;){
 const Q=live.map((_,i)=>E[i].some(([d,j])=>live[j]));
 if(Q.every((x,i)=>x===live[i]))break;
 live=Q;
}
E=E.map(ar=>ar.filter(([d,j])=>live[j]));
function bounds(w){
 // Direct forward matrix, not Python rational reduced-division steps.
 let a=1n,b=0n,c=0n,d=1n;
 for(const z of w){const n=BigInt(z);[a,b,c,d]=[b,a+n*b,d,c+n*d];}
 const Q=w.length%2?[...J].reverse():J;
 return Q.map(([x,y])=>[a*x+b*y,c*x+d*y]);
}
function greedy(i,lower){
 let s=i,w='';
 for(let k=0;k<48;k++){
  let [d,j]=lower===(k%2===0)?E[s].at(-1):E[s][0];
  w+=d;s=j;
 }
 return bounds(w)[lower?0:1];
}
const box=S.map((_,i)=>live[i]?[greedy(i,true),greedy(i,false)]:null);
const cs=row=>[row.l,row.r,...row.g].join(',');
const lookup=new Map(rows.map((r,i)=>[cs(r),i]));
const next=[];
let bad=0;
if(lookup.size!==1210 || rows[0].g.join(',')!=='10,-11,0,-10')throw Error('chart header');
for(const row of rows){
 const m=row.g.map(BigInt),[a,b,c,d]=m;
 const left=+row.splitLeft,s=left?row.l:row.r;
 const v=[];
 for(const [z,j] of E[s]){
  const f=BigInt(z),p=left?j:row.l,q=left?row.r:j;
  const r=left?norm([b,a+b*f,d,c+d*f]):norm([a*f-c,b*f-d,-a,-b]);
  const idx=lookup.get([p,q,...r].join(','));
  const w=r;
  const corners=[];
  for(const X of box[p])for(const Y of box[q]){
   const [x,xd]=X,[y,yd]=Y;
   corners.push([w[2]*x*y+w[3]*xd*y-w[0]*x*yd-w[1]*xd*yd,xd*yd]);
  }
  const lo=corners.reduce(min), hi=corners.reduce(max);
  const away=lo[0]>0n?lo:hi[0]<0n?[-hi[0],hi[1]]:null;
  if(!!away===(idx!==undefined) || (idx!==undefined && !row.edges.some(([i,k,l])=>i===idx&&k===z&&l===left)))throw Error('adjacency mismatch');
  const [n,h]=box[j][1];
  v.push([idx,left,f*h+n,h,away]);
  bad+=+(idx===undefined);
 }
 next.push(v);
}
if(bad!==1997)throw Error('rejection count');
for(let n=0;n<nds.length;n++){
 const depth=nds[n];
 const memo=new Map(), work=new Set();
 function threshold(i,l,r){
  if(l===depth && r===depth && rows[i].live)return [null,0];
  const k=i*(depth+1)**2+l*(depth+1)+r;
  if(memo.has(k))return memo.get(k);
  if(work.has(k))throw Error('no finite guard');
  work.add(k);
  let lo=null,N=0;
  for(const [j,s,a,b,g] of next[i]){
   const [v,t]=g?[g[0]*den/g[1],0]:threshold(j,Math.min(depth,l+s),Math.min(depth,r+1-s));
   N=Math.max(N,t+1);
   if(v!==null){
    const z=v*b/a;
    lo=lo===null||z<lo?z:lo;
   }
  }
  work.delete(k); const out=[lo,N];memo.set(k,out);return out;
 }
 const [lo,N]=threshold(0,0,0);
 if(lo===null||lo<=0n)throw Error('guard disappeared');
 if(expected[n]!==null && lo<=10n*den/10n**BigInt(expected[n]))throw Error('threshold not strictly certified');
 console.log(JSON.stringify({depth,represented:memo.size,longest:N,threshold:Number(lo)/Number(10n*den)}));
}
// Independent finite dominance collar and spacing census.
let C=[new Set(),new Set()], G=new Set(), todo=[[0,'','']], yes=0, no=0;
const hgt=(w,side)=>{
 const a=bounds(rev(w.slice(0,7))),b=bounds(w.slice(8));
 return plus([BigInt(w[7]),1n],plus(a[side],b[side]));
};
while(todo.length){
 const [i,a,b]=todo.pop();
 if(Math.min(a.length,b.length)>=14){
  const as=a.slice(0,14),bs=b.slice(0,14);
  const w=rev(as)+'3'+bs,E=[];
  for(let k=7;k<=21;k++)if(k!==14 && w[k]==='3')E.push(w.slice(k-7,k+8));
  if(E.some(z=>cmp(hgt(z,0),[target,10n])>0n)){no++;continue;}
  if(E.some(z=>cmp(hgt(z,1),[4099131n,1000000n])>=0n))throw Error('missing dominance');
  yes++;C[0].add(as);C[1].add(bs);G.add(as.slice(0,12)+bs.slice(0,12));
 } else {
  for(const [j,d,s] of rows[i].edges)if(rows[j].live)todo.push([j,a+(s?d:''),b+(s?'':d)]);
 }
}
if(yes!==202||no!==4)throw Error('prefix census');
for(const c of C){
 const H=[...c].map(bounds).sort((a,b)=>Number(sign(cmp(a[0],b[0]))));
 let gap=[1n,1n];
 for(let i=1;i<H.length;i++){
  const [p,q]=H[i-1][1];
  const d=plus(H[i][0],[-p,q]);
  gap=min(gap,d);
 }
 if(H.length!==168 || cmp(gap,[18n,10n**12n])<=0n)throw Error('splice collar overlap');
 console.log(JSON.stringify({collars:H.length,minGap:Number(gap[0])/Number(gap[1])}));
}

todo=[[0,'','']];let badShort=new Set();
while(todo.length){
 const [i,a,b]=todo.pop();
 if(Math.min(a.length,b.length)>=12){
  const ab=a.slice(0,12)+b.slice(0,12);
  if(!G.has(ab)){
   badShort.add(ab);
   const w=rev(a.slice(0,12))+'3'+b.slice(0,12);
   let ok=false;
   for(let k=0;k<w.length;k++)if(k!==12&&w[k]==='3'){
    const u=bounds(rev(w.slice(Math.max(k-7,0),k)))[0],v=bounds(w.slice(k+1,k+8))[0];
    if(cmp(plus([3n,1n],plus(u,v)),[41007n,10000n])>0n)ok=true;
   }
   if(!ok)throw Error('unresolved truncated collar');
  }
 } else for(const [j,d,s] of rows[i].edges)if(rows[j].live)todo.push([j,a+(s?d:''),b+(s?'':d)]);
}
if(badShort.size!==2)throw Error('short-collar count');
console.log(JSON.stringify({shortRejected:badShort.size,minExcess:0.0007}));
