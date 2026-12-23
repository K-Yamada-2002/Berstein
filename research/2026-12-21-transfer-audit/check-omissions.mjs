import {readFileSync as read} from 'node:fs';
const root='research/2026-12-21-transfer-audit/';
const source=JSON.parse(read('research/2026-12-20-width/maxima.json')).cp35.bans;
const rev=s=>[...s].reverse().join('');
const compare=([a,b],[c,d])=>a*d-c*b;
function cf(w,p,q) {
 for(const d of [...w].reverse()) [p,q]=[q,p+BigInt(d)*q];
 return [p,q];
}
function low(w) {
 const a=cf(w,0n,1n),b=cf(w,1n,1n);
 return compare(a,b)<=0n ? a:b;
}
function sum([a,b],[c,d]){return [a*d+b*c,b*d]}
function check(path,target) {
 const data=JSON.parse(read(root+path));
 const checked=new Set(),safe=[];
 for (const [word,rec] of Object.entries(data)) {
  const v=rev(word);
  if(!source.includes(word)||!source.includes(v)||checked.has(word))throw Error('not an orbit');
  checked.add(word);checked.add(v);
  if(rec.result==='safe'){safe.push(word);continue;}
  if(rec.result!=='unsafe')throw Error('unresolved witness');
  const omit=new Set([word,v]), remain=source.filter(x=>!omit.has(x));
  const [l,r]=rec.prefix;
  const k=Math.max(...remain.map(w=>w.length));
  const s='2'.repeat(k)+rev(l)+'3'+r+'2'.repeat(k);
  if(remain.some(w=>s.includes(w)||!w.includes('3')))
   throw Error('illegal all-2 completion');
  const h=sum(sum(low(l),low(r)),[3n,1n]);
  if(compare(h,target)<=0n||compare(h,rec.lower.split('/').map(BigInt))!==0n)
   throw Error('incorrect lower bound');
 }
 if(checked.size!==source.length)throw Error('missing orbit');
 return safe;
}
const a=check('redundant-bans.json',[409999n,100000n]);
const b=check('thin-second.json',[89799781n,21900000n]);
if(a.length||b.length!==6) throw Error('unexpected result');
const c=new Set(b.flatMap(w=>[w,rev(w)]));
const expected=source.filter(w=>!c.has(w));
const reduced=JSON.parse(read(root+'relaxed-language.json'));
if(JSON.stringify(expected)!==JSON.stringify(reduced.bans))throw Error('lost permitted language');
console.log(JSON.stringify({orbits:21,strictViolations:21,relaxedViolations:15,relaxedBans:expected.length}));
