/* All admissible ending contexts and a direct finite-word check. When the
   all-2 gap exceeds twice the radius, no checked rival sees both zones. */
import fs from 'node:fs';import assert from 'node:assert/strict';
const s=JSON.parse(fs.readFileSync(process.argv[2])), B=s.bans;
const legal=(w)=>!B.some(v=>w.includes(v));
const N=Math.max(...B.map(w=>w.length));
const contexts=[...new Set(B.flatMap(w=>Array.from({length:w.length},(_,j)=>w.slice(0,j))).filter(legal))].sort((a,b)=>b.length-a.length||a.localeCompare(b));
assert.deepEqual(new Set(contexts),new Set(Object.keys(s.pads)));
assert(s.safe_outward_contexts===contexts.length);
assert(/^2+$/.test(s.separator)&&s.separator.length>=2*s.guard_radius+N);
assert(B.every(w=>/[^2]/.test(w)));
for(const w of contexts){
 assert(/^[123]*$/.test(s.pads[w]));
 assert(legal(w+s.pads[w]+s.separator));
}
let level=[''],tested=1;for(let l=1;l<=12;l++){
 level=level.flatMap(w=>['1','2','3'].map(d=>w+d).filter(legal));
 for(const w of level){const c=contexts.find(v=>w.endsWith(v));assert(legal(w+s.pads[c]+s.separator));tested++;}
}
console.log(JSON.stringify({contexts:contexts.length,legal_finite_words:tested,separator_length:s.separator.length,passed:true}));
