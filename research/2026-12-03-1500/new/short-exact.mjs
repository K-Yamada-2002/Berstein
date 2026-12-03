
const rev=s=>[...s].reverse().join("");
const cmp=([a,b],[c,d])=>{let z=a*d-c*b;return z<0n?-1:z>0n?1:0};
const add=([a,b],[c,d])=>[a*d+b*c,b*d];
const sub=([a,b],[c,d])=>[a*d-b*c,b*d];
const approx=([a,b])=>Number(a)/Number(b);
const exact=([a,b])=>{const gcd=(a,b)=>b?gcd(b,a%b):a;const g=gcd(a<0n?-a:a,b);return (a/g)+"/"+(b/g)};
const q=s=>{let [a,b=""]=s.split(".");return [BigInt(a+b),10n**BigInt(b.length)]};
const ok=(s,B)=>!B.some(w=>s.endsWith(w));
const C=(s)=>{let m=[1n,0n,0n,1n];for(const d of s)m=extend(m,d);return m};
const extend=([a,b,c,d],k)=>[b,a+BigInt(k)*b,d,c+BigInt(k)*d];
const X=([a,b,c,d])=>{let x=[a+4n*b,c+4n*d],y=[4n*a+5n*b,4n*c+5n*d];return cmp(x,y)<0?[x,y]:[y,x]};
const plus=(l,r)=>{const [a,b]=X(l),[c,d]=X(r);return [add(add(a,c),[3n,1n]),add(add(b,d),[3n,1n])]};
function screen(B,pair,lo,hi,dep,cap,balanced=true){
  let Q=[[...pair,...pair.map(C)]], visits=0, leaves=[],maxDepth=0;
  while(Q.length){
    let [l,r,lm,rm]=Q.pop();visits++;
    if(visits>cap)return {visits,leaves:leaves.length,unfinished:Q.length+1};
    let [a,b]=plus(lm,rm);
    if(cmp(b,lo)<0||cmp(a,hi)>0)continue;
    let depth=l.length+r.length;maxDepth=Math.max(maxDepth,depth);
    if(depth>=dep){leaves.push([cmp(a,lo)<0?lo:a,cmp(b,hi)>0?hi:b]);continue;}
    if(balanced?lm[3]<=rm[3]:l.length<=r.length){for(const d of "123")if(ok(l+d,B))Q.push([l+d,r,extend(lm,d),rm]);}
    else{for(const d of "123")if(ok(r+d,B))Q.push([l,r+d,lm,extend(rm,d)]);}
  }
  leaves.sort((a,b)=>cmp(a[0],b[0]));
  let end=lo,gaps=0,largest=null,measure=0;
  function gap(a,b){if(cmp(a,b)>=0)return;gaps++;const w=sub(b,a);measure+=approx(w);if(!largest||cmp(w,largest[2])>0)largest=[a,b,w];}
  for(const [a,b] of leaves){gap(end,a);if(cmp(end,b)<0)end=b;}
  gap(end,hi);
  return {visits,leaves:leaves.length,maxDepth,gaps,measure,largest:largest?.map(exact),largest_float:largest?.map(approx)};
}
const models={s:["131"],t:["1312","2131","313"],f:["1312","1313","2131","3131"],w:["1313","3131","21312","311131213","312131113","131212131","2121311131212"]};
const root=["111321","121331"],g1=["111321113221322","121331211131122"],g2=["11132111233","12133132211"];
const win={a:["4.3736481599","4.3736481601"],b:["4.373644840","4.373644844"],aw:["4.373648142","4.373648169"],bw:["4.373644765","4.373644883"],all:["4.373637185009","4.373676788059345"]};

const jobs=[["t","a",g1],["f","b",g2],["s","b",g2],["t","a",root],["f","b",root],["s","b",root],["s","aw",root],["t","bw",root],["w","a",root],["w","b",root]];
let out=[];
for(const [k,w,pair] of jobs){for(const d of [34,42,50]){const t=Date.now(), o=screen(models[k],pair,...win[w].map(q),d,260000);out.push({k,w,pair,d,elapsed_ms:Date.now()-t,...o});if(o.unfinished)break;}}
console.log(JSON.stringify(out,null,2));
