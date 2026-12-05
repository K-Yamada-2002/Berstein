import fs from 'node:fs';
import assert from 'node:assert/strict';
const K=JSON.parse(fs.readFileSync(process.argv[2]));
const rev=w=>[...w].reverse().join('');
const is=(w,W)=>W.every(x=>!w.includes(x));
const R=K.bans.map(rev);
const state=(w,P)=>P.find(s=>w.endsWith(s));
const left=Object.keys(K.left_pads).sort((a,b)=>b.length-a.length),right=Object.keys(K.right_pads).sort((a,b)=>b.length-a.length);
const prefix=(W)=>[...new Set(W.flatMap(z=>Array.from({length:z.length},(_,i)=>z.slice(0,i))).filter(z=>is(z,W)))].sort();
assert.deepEqual(left.slice().sort(),prefix(R));assert.deepEqual(right.slice().sort(),prefix(K.bans));
assert(K.separator.length>=Math.max(...K.bans.map(w=>w.length)));
let passed=0;for(const x of right)for(const y of left){assert(is(x+K.right_pads[x]+K.separator+rev(K.left_pads[y]+'' )+rev(y),K.bans));passed++;}
let test=[''];
for(let n=1;n<=12;n++)test=test.flatMap(s=>[...'123'].map(d=>s+d).filter(v=>is(v,K.bans)||is(v,R)));
let counts=[0,0];
for(const s of test){
 if(is(s,K.bans)){
  const q=state(s,right);assert(is(s+K.right_pads[q]+K.separator,K.bans));counts[0]++;
 }
 if(is(s,R)){
  const q=state(s,left);assert(is(s+K.left_pads[q]+K.separator,R));counts[1]++;
 }
}
assert.deepEqual(K.oriented_pairs,passed);
assert.deepEqual(K.bans.slice().sort(),R.slice().sort());
assert.deepEqual(counts,[counts[0],counts[0]]);
console.log(JSON.stringify({legal_pair_seams:passed,fixed_length_controls:counts,reversal_invariant:true}));
