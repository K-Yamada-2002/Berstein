// Reconstruct the 56-state chart from the #66 grammar and 12 refinements.
// Outputs the exact payload; --check compares it with the checked Lean declarations.
import fs from 'node:fs';
const abs=n=>n<0n?-n:n;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a||1n}
function Q(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}let g=gcd(n,d);return [n/g,d/g]}
const add=([a,b],[c,d])=>Q(a*d+c*b,b*d),sub=([a,b],[c,d])=>Q(a*d-c*b,b*d),mul=([a,b],[c,d])=>Q(a*c,b*d),div=([a,b],[c,d])=>Q(a*d,b*c),cmp=([a,b],[c,d])=>a*d-c*b,min=(a,b)=>cmp(a,b)<0n?a:b,max=(a,b)=>cmp(a,b)>0n?a:b;
const extents=xs=>[xs.reduce(min),xs.reduce(max)], f=x=>Number(x[0])/Number(x[1]),str=x=>x.map(String).join("/");

const rev=x=>[...x].reverse().join(""), ds=[..."123"], J=[Q(2637,10000),Q(7914,10000)];
function mat(w){let a=0n,b=0n,c=0n,d=1n;a=1n;for(const x of w){let v=BigInt(x);[a,b,c,d]=[b,a+v*b,d,c+v*d]}return [a,b,c,d]}
function outer(w,I){const [a,b,c,d]=mat(w);return extents(I.map(x=>div(add(mul(Q(a),x),Q(b)),add(mul(Q(c),x),Q(d)))))}
const W="1313,3131,21312,31113121,12131113,21113121,12131112".split(",");
const lex=(a,b)=>a<b?-1:a>b?1:0;
const P=[...new Set(W.flatMap(b=>Array.from({length:b.length},(_,i)=>b.slice(0,i))))].sort((a,b)=>b.length-a.length||lex(a,b));const ctx=w=>P.find(p=>w.endsWith(p));const avoids=w=>!W.some(b=>w.includes(b));
let live=new Set(P.filter(avoids));while(true){let s=new Set([...live].filter(p=>ds.some(d=>avoids(p+d)&&live.has(ctx(p+d)))));if(s.size===live.size)break;live=s}
const legal=w=>avoids(w)&&live.has(ctx(w));const hist=w=>[ctx(w),w.length%2,w.slice(-2)].join("|");
const reps=new Map(), todo=[""], visited=new Set([hist("")]);for(let i=0;i<todo.length;i++){let w=todo[i],k=hist(w);if(w.length>=2&&!reps.has(k))reps.set(k,w);for(const d of ds){let u=w+d;if(legal(ctx(w)+d)&&!visited.has(hist(u))){visited.add(hist(u));todo.push(u)}}}
const K=[...reps.keys()].sort((a,b)=>{const A=a.split("|"),B=b.split("|");for(let i=0;i<3;i++){let d=lex(A[i],B[i]);if(d)return d;}return 0;});
const seeds=new Map(K.map(k=>[k,[]])), el=new Map(K.map(k=>[k,[]]));
let R=new Map(K.map(k=>{let p=reps.get(k);return [k,outer(rev(p.slice(-Math.max(2,ctx(p).length))),J)]}));const start=R;
const roots="12123121231211 2123313312111 1212312123122 2123313312121 1211 1311 1221 1332 11 12 132 133 11111 1212".split(" ");
for(const u of roots){let k=hist(u);if(!R.has(k))continue;const [a,b,c,d]=mat(u),v=Q(c,d);if(cmp(R.get(k)[0],v)<=0n&&cmp(v,R.get(k)[1])<=0n)seeds.get(k).push(v)}
for(const k of K){let p=reps.get(k);for(const d of ds)if(legal(ctx(p)+d))el.get(hist(p+d)).push([k,d])}
for(let k=0;k<12;k++){R=new Map(K.map(s=>{let z=seeds.get(s).concat(el.get(s).flatMap(([u,d])=>outer(d,R.get(u)))); return [s,z.length?extents(z):start.get(s)]}))}

const result={
  labels:K.map(k=>k.split("|")),
  boxes:K.map(k=>R.get(k).map(str)),
  edges:K.flatMap((k,t)=>el.get(k).map(([u,d])=>[K.indexOf(u),+d,t])),
  seeds:roots.filter(w=>R.has(hist(w))&&seeds.get(hist(w)).some(q=>cmp(q,Q(mat(w)[2],mat(w)[3]))===0n)).map(w=>[K.indexOf(hist(w)),w])
};
if (process.argv.includes('--check')) {
  const load=f=>fs.readFileSync(new URL(f, import.meta.url), 'utf8');
  const chart=load('AdaptiveChart.lean');
  const labels=load('AdaptiveChartLabels.lean');
  const physical=load('AdaptivePhysicalSample.lean');
  const eq=(x,y)=>{if (JSON.stringify(x)!==JSON.stringify(y)) throw new Error('graph payload mismatch'); };
  const q=s=>s.replace(/[ ()]/g,'').includes('/')?s.replace(/[ ()]/g,''):s.replace(/[ ()]/g,'')+'/1';
  eq([...chart.matchAll(/^  \| (\d+) => ⟨([^,]+), ([^⟩]+)⟩$/gm)].map(m=>[q(m[2]),q(m[3])]),result.boxes);
  eq([...chart.matchAll(/^  ⟨(\d+), (\d+), (\d+)⟩,?$/gm)].map(m=>m.slice(1).map(Number)),result.edges);
  eq([...labels.matchAll(/^  ⟨\[([^\]]*)\], (true|false), \[([^\]]*)\]⟩,?$/gm)].map(m=>[m[1].replace(/[, ]/g,''),m[2]==='true'?'1':'0',m[3].replace(/[, ]/g,'')]),result.labels);
  const line=physical.match(/def seedEntries : List \(Nat × List Nat\) :=\n([^\n]+)/)[1];
  eq([...line.matchAll(/\((\d+), \[([^\]]*)\]\)/g)].map(m=>[+m[1],m[2].replace(/[, ]/g,'')]),result.seeds);
  console.log('56 exact boxes and labels, 144 digit edges, 7 seeds match');
function canon(p,c){for(let i=1;i<=c.length;i++){if(c.length%i===0&&c.slice(0,i).repeat(c.length/i)===c){c=c.slice(0,i);break}}while(p&&p.at(-1)===c.at(-1)){p=p.slice(0,-1);c=c.at(-1)+c.slice(0,-1)}return[p,c]}
function cyc(p,low){let w="", seen=new Map();while(!seen.has(p+":"+low)){seen.set(p+":"+low,w.length);let x=(low?[...ds].reverse():ds).find(d=>legal(p+d));w+=x;p=ctx(p+x);low=!low}const k=seen.get(p+":"+low);return canon(w.slice(0,k),w.slice(k))}
const pair=(k)=>{let [s,p]=k.split("|");return cyc(s,p==="0")};
const tail=([p,c])=>outer((p+c.repeat(100)).slice(0,90),J);
let next=[""], all=[""];for(let i=0;i<4;i++){next=next.flatMap(u=>ds.map(d=>u+d));all.push(...next)}
for(const k of reps.keys()){let [p,c]=pair(k),b=(p+c.repeat(11)).slice(0,10);for(let i=0;i<10;i++)for(const d of ds)all.push(b.slice(0,i)+d)} // reps iteration same as Python
const moves=[...new Set(all)], st=K[0], w=reps.get(st), rr=R.get(st), At=pair(st), A=tail(At);
const observed=new Map;
const witness=fs.readFileSync(new URL('witness.txt',import.meta.url),'utf8');
for(const x of witness.split("\n"))if(x.startsWith("hop ")){const z=x.slice(4).split(" ").map(BigInt);for(const i of [1,2])observed.set(Number(z[i]),true)}
const tails=new Map;
const get=t=>{const k=t.join(":");if(!tails.has(k))tails.set(k,tails.size)};
const bp=(k,u)=>{let p=reps.get(k), s=ctx(p+u),par=(p.length+u.length)%2;return[cyc(s,par===0),cyc(s,par!==0)].map(([p,c])=>canon(u+p,c))};
get(At);for(const u of moves)if(legal(ctx(w)+u))bp(st,u).forEach(get);

  const leanTail=load('AdaptiveTailPrefix.lean');
  const leanDeriv=load('AdaptiveDerivative.lean');
  const leanMoves=load('AdaptivePhysicalSample.lean');
  const words=[...tails.keys()];
  const normDigits=s=>s.replace(/[, ]/g, '');
  const parsedTails=[...leanTail.matchAll(/^  \| (\d+) => some \{ pre := \[([^\]]*)\], period := \[([^\]]*)\] \}$/gm)];
  const baseTails=[...load('AdaptiveTransportData.lean').matchAll(/^  \| (\d+) => ⟨dy \d+, dy \d+⟩$/gm)].map(m=>+m[1]);
  eq(parsedTails.map(m=>+m[1]),baseTails);
  for(const [,i,p,c] of parsedTails) eq(normDigits(p)+":"+normDigits(c),words[+i]);
  const parsedMoves=[...leanMoves.matchAll(/^  \| (\d+) => some \[([^\]]*)\]$/gm)];
  eq(parsedMoves.map(m=>+m[1]),[...observed.keys()].sort((a,b)=>a-b));
  for(const [,i,w] of parsedMoves) eq(normDigits(w),moves[+i]);
  const parsedDerivs=[...leanDeriv.matchAll(/^  \| (\d+) => some ⟨(\d+), (\d+), (\d+), (\d+), \{ pre := \[([^\]]*)\], period := \[([^\]]*)\] \}⟩$/gm)];
  eq(parsedDerivs.map(m=>+m[1]),[...observed.keys()].sort((a,b)=>a-b));
  for(const [,i,a,b,c,d,p,period] of parsedDerivs){
    const u=moves[+i];
    eq([a,b,c,d],mat(u).map(String));
    const [stem,cycle]=pair(hist(w+u));
    eq([normDigits(p),normDigits(period)],[stem,cycle]);
  }
  console.log('13 tagged extremal tails and 8 sample move/child anchors match');


} else console.log(JSON.stringify(result,null,2));
