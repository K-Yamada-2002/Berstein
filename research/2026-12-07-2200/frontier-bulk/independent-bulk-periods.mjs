/* Independent integer check, no reuse of the DFA or the Python CF matrix.
   For a represented periodic sequence the largest local value is exactly
   both a Lagrange value and a Markov value. */
import fs from 'node:fs';
import assert from 'node:assert/strict';
const order=([a,b],[c,d])=>a*d-b*c;
const plus=([a,b],[c,d])=>[a*d+c*b,b*d];
const exact=x=>{const [l,r='']=x.split('.');return [BigInt(l+r),10n**BigInt(r.length)];};
const cf=(digits,terminal)=>[...digits].reduceRight(([p,q],x)=>[q,p+BigInt(x)*q],terminal);
const outer=w=>{const a=cf(w,[1n,4n]),b=cf(w,[4n,5n]);return order(a,b)<=0n?[a,b]:[b,a]};
let words=0, phases=0,limitcheck=0;
for (const f of process.argv.slice(2)){
 const z=JSON.parse(fs.readFileSync(f,'utf8'));
 const caps=exact(z.certified_bulk[0]);let prior;
 for(const q of z.periodic_controls){
  const p=q.word,n=p.length,k=Number(process.env.CF_TERMS??92);
  assert(Number.isSafeInteger(k)&&k>0);
  for(const b of z.bans)assert(!(p.repeat(2+Math.ceil(b.length/n))).includes(b));
  const bounds=[];
  for(let i=0;i<n;i++){
   const arm=d=>Array.from({length:k},(_,j)=>p[(i+d*(j+1)+k*n)%n]).join('');
   const l=outer(arm(-1)),r=outer(arm(1)),c=[BigInt(p[i]),1n];++phases;
   bounds.push([plus(c,plus(l[0],r[0])),plus(c,plus(l[1],r[1]))]);
  }
  const lo=bounds.reduce((a,b)=>order(a,b[0])>0n?a:b[0],bounds[0][0]);
  const hi=bounds.reduce((a,b)=>order(a,b[1])>0n?a:b[1],bounds[0][1]);
  assert(order(exact(q.lower),lo)<=0n&&order(hi,exact(q.upper))<=0n);
  assert(order(hi,caps)<0n);
  if(prior&&order(prior,lo)<0n)++limitcheck;
  prior=hi;++words;
 }
}
console.log(JSON.stringify({words,phases,all_exactly_below_cap:true,successive_growth_examples:limitcheck}));
