import fs from 'node:fs';import assert from 'node:assert/strict';
const q=s=>{const [n,d='1']=s.split('/');return [BigInt(n),BigInt(d)]};
const decimal=s=>{const [a,b='']=s.split('.');return [BigInt(a+b),10n**BigInt(b.length)]};
const cf=(w,x)=>[...w].reduceRight(([a,b],d)=>[b,BigInt(d)*b+a],x);
const cmp=([a,b],[c,d])=>a*d-b*c;
const add=([a,b],[c,d])=>[a*d+c*b,b*d];
const hull=w=>{const a=cf(w,[0n,1n]),b=cf(w,[1n,1n]);return cmp(a,b)<0n?[a,b]:[b,a]};
let T=0n;const U=10n**12n;
for(let a=1n;a<3n;a++)for(let b=1n;b<3n;b++)for(let c=1n;c<3n;c++){
 // Bottom row for the three-digit continuant: c_*=ab+1, d_*=abc+a+c.
 T+=5n*U/(5n*(a*b*c+a+c)+4n*(a*b+1n));
}
assert(T*199n>U*200n);
assert(5n**6n*200n**2000n>19n**6n*199n**2000n);
for(const f of process.argv.slice(2)){
 const g=JSON.parse(fs.readFileSync(f.replace('.results.jsonl','.proposed.json')));
 const H=JSON.parse(fs.readFileSync(f.replace('.results.jsonl','.audit.json')));
 assert(H.passed);
 for(const x of fs.readFileSync(f,'utf8').trim().split('\n').map(JSON.parse)){
  if(!x.found)continue;
  assert.deepEqual(x.bans,g.bans);assert.deepEqual(x.root,g.root);
  assert(x.bans.every(w=>w.includes('3')&&!w.includes('22')));
  for(let i=0;i<2;i++){
   const s=x.sealed[i];assert(s.startsWith(x.cylinders[i])&&s.startsWith(x.root[i]));
   assert(s.endsWith('22')&&x.bans.every(w=>!s.includes(w)));
  }
  const [a,b]=hull(x.sealed[0]),[c,d]=hull(x.sealed[1]);const z=[add([3n,1n],add(a,c)),add([3n,1n],add(b,d))];
  assert(z.every((p,i)=>cmp(p,q(x.interval[i]))===0n));
  assert(cmp(z[0],q(x.window[0]))>0n&&cmp(z[1],q(x.window[1]))<0n);
  assert(cmp(z[0],decimal(H.exact_range[1]))>0n);
  console.log(JSON.stringify({extra_ban:x.bans.at(-1),trial:x.trial,sealed:x.sealed,interval:x.interval,binary_block3_lower_weight:String(T)+'/'+String(U),verified:true}));
 }
}
