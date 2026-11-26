'use strict';
process.stdout.write((function(){

const Q=10n**15n,D=Q*Q;
const J=[5n*Q/19n,(19n*Q+23n)/24n];
function step(d,[l,h]){const n=BigInt(d)*Q;return [D/(n+h),(D+n+l-1n)/(n+l)];}
function fold(s,x=J){for(let i=s.length-1;i>=0;i--)x=step(s[i],x);return x;}
function rev(s){return [...s].reverse().join("");}
function scan(low,high,limit,roots,each){
 const report=[];
 let level=roots.map(([a,b],i)=>[a,b,i]);
 for(let depth=roots[0][0].length;depth<=limit;depth++){
  const next=[];const counts=Array(roots.length).fill(0);
  for(const [a,b,r] of level){
   const [al,ah]=fold(a),[bl,bh]=fold(b);
   let l=3n*Q+al+bl,h=3n*Q+ah+bh;
   if(l<low)l=low;if(h>high)h=high;if(l>h)continue;
   const w=rev(a)+"3"+b;
   const pre=[J],post=[];post[w.length]=J;
   for(let i=0;i<w.length;i++)pre[i+1]=step(w[i],pre[i]);
   for(let i=w.length-1;i>=0;i--)post[i]=step(w[i],post[i+1]);
   for(let i=0;i<w.length;i++)if(w[i]==="3"&&i!==a.length){
    const c=3n*Q+pre[i][0]+post[i+1][0];if(c>l)l=c;
   }
   if(l>h)continue;
   counts[r]++;each?.(depth,a,b,l,h,r,w);
   if(depth<limit)for(const x of "123")for(const y of "123")next.push([a+x,b+y,r]);
  }
  report.push([depth,counts]);level=next;
 }
 return report;
}
function capped(a,b,w){
 const C=fold("2".repeat(14));
 const [al,ah]=fold(a,C),[bl,bh]=fold(b,C);const l=3n*Q+al+bl,h=3n*Q+ah+bh;
 const pre=[C],post=[];post[w.length]=C;
 for(let i=0;i<w.length;i++)pre[i+1]=step(w[i],pre[i]);
 for(let i=w.length-1;i>=0;i--)post[i]=step(w[i],post[i+1]);
 for(let i=0;i<w.length;i++)if(w[i]==="3"&&i!==a.length&&3n*Q+pre[i][1]+post[i+1][1]>=l)return null;
 return [l,h];
}
const low=4101940310000000n,high=4101941430000000n;
const roots=[["121211","212331"],["121212","212212"],["121212","212213"],["121213","212211"],["121321","212111"],["121331","212112"]];
function gaps(list,low,high){
 const res=[];list.sort(([a],[b])=>a<b?-1:a>b?1:0);let e=low;
 for(const [l,h] of list){if(l>e)res.push([e,l]);if(h>e)e=h;}
 if(e<high)res.push([e,high]);
 return res.sort((a,b)=>a[1]-a[0]>b[1]-b[0]?-1:1);
}
function maxPossibleGap(witnesses,low,high){
 witnesses.sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);
 let end=low;const pairs=[];
 for(const [lo,hi] of witnesses){if(hi>end)pairs.push([end,hi]);if(lo>end)end=lo;}
 pairs.push([end,high]);return pairs.sort((a,b)=>a[1]-a[0]>b[1]-b[0]?-1:1);
}

const wi=[];
const level13=[];
scan(low,high,13,roots,(d,a,b,l,h,r,w)=>{
 if(d!==13)return;
 level13.push([a,b,r]);
 const v=capped(a,b,w); if(v&&low<=v[0]&&v[1]<=high)wi.push([...v,a,b]);
});
function union(list){
 list.sort(([a],[b])=>a<b?-1:a>b?1:0);const res=[];
 for(const [lo,hi] of list){const last=res.at(-1);if(last&&lo<=last[1]){if(hi>last[1])last[1]=hi;}else res.push([lo,hi]);}
 return res;
}
let level=level13;
const history=[];
for(let depth=14;depth<=17;depth++){
 const old=wi.length;
 const active=union(maxPossibleGap(wi,low,high).filter(([l,h])=>h-l>100000n));
 if(!active.length)break;
 function hits(l,h){
  let left=0,right=active.length;
  while(left<right){const m=(left+right)>>1;if(active[m][1]<l)left=m+1;else right=m;}
  return left<active.length&&active[left][0]<=h;
 }
 const next=[];
 let tests=0;
 for(const [a,b] of level){
  const [al,ah]=fold(a),[bl,bh]=fold(b);
  if(!hits(3n*Q+al+bl,3n*Q+ah+bh))continue;
  for(const x of "123")for(const y of "123"){
   const s=a+x,t=b+y;
   const [sl,sh]=fold(s),[tl,th]=fold(t);
   if(!hits(3n*Q+sl+tl,3n*Q+sh+th))continue;
   tests++;next.push([s,t]);const v=capped(s,t,rev(s)+"3"+t);
   if(v&&low<=v[0]&&v[1]<=high&&hits(...v))wi.push([...v,s,t]);
  }
 }
 const top=maxPossibleGap(wi,low,high)[0];
 history.push({depth,active:active.length,tests,newWitnesses:wi.length-old,top:top.map(String),width:String(top[1]-top[0])});
 level=next;
}

const chain=[];
wi.sort((a,b)=>a[1]<b[1]?-1:a[1]>b[1]?1:0);
let lower=low,upper=low,index=0;
while(high-lower>100000n){
 let candidate=null;
 while(index<wi.length&&wi[index][1]<=lower+100000n){
  const entry=wi[index++];
  if(entry[0]>upper&&(!candidate||entry[0]>candidate[0])) candidate=entry;
 }
 if(!candidate)throw Error("unable to extend chain");
 chain.push(candidate);[lower,upper]=candidate;
}
const cmp=([p,q],[r,s])=>p*s-r*q;
const rationalJ=[[5n,19n],[19n,24n]];
function rationalBounds(word,ends){
 let a=1n,b=0n,c=0n,d=1n;
 for(const digit of word){const x=BigInt(digit);[a,b,c,d]=[b,a+b*x,d,c+d*x];}
 const pair=ends.map(([p,q])=>[a*p+b*q,c*p+d*q]);
 return cmp(...pair)<=0n?pair:pair.reverse();
}
const rationalCap=rationalBounds("2".repeat(14),rationalJ);
function rationalHeight(a,b,side){
 const [p,q]=rationalBounds(a,rationalCap)[side];
 const [r,s]=rationalBounds(b,rationalCap)[side];
 return [3n*q*s+p*s+r*q,q*s];
}
let prev=[low,Q], rationalUpper=[low,Q];
const addTol=([p,q])=>[10000000000n*p+q,10000000000n*q];
for(const [l,h,a,b] of chain){
 const rl=rationalHeight(a,b,0),rh=rationalHeight(a,b,1);
 if(cmp(rl,[l,Q])<0n||cmp(rh,[h,Q])>0n||cmp(rl,rationalUpper)<=0n||cmp(rh,addTol(prev))>0n)throw Error("rational spacing");
 const w=rev(a)+"3"+b;
 for(let i=0;i<w.length;i++)if(w[i]==="3"&&i!==a.length&&cmp(rationalHeight(rev(w.slice(0,i)),w.slice(i+1),1),rl)>=0n)throw Error("competitor");
 prev=rl;rationalUpper=rh;
}
if(cmp([high,Q],addTol(prev))>0n||cmp(rationalUpper,[high,Q])>=0n)throw Error("far end");
return chain.map(([, ,a,b])=>a+' '+b).join('\n')+'\n';
})());
