import assert from 'node:assert/strict';
const bans=process.argv[2].split(','), rev=w=>[...w].reverse().join(''),A='123',d=Math.max(...bans.map(w=>w.length));
assert(bans.every(w=>bans.includes(rev(w))&&w.includes('3')));
const good=w=>bans.every(b=>!w.includes(b));
const P=[...new Set(bans.flatMap(w=>Array.from({length:w.length},(_,i)=>w.slice(0,i))))].sort((a,b)=>b.length-a.length);
const ctx=w=>P.find(a=>w.endsWith(a)), goal=ctx('2'.repeat(d));
const states=[''];for(const s of states)for(const a of A)if(good(s+a)&&!states.includes(ctx(s+a)))states.push(ctx(s+a));
const table={};for(const s of states){
 const q=[[s,'']],seen=new Set([s]);let done=false;
 for(const [u,w] of q){if(u===goal){table[s]=w;done=true;break;}
  for(const a of '213')if(good(u+a)){const v=ctx(u+a);if(!seen.has(v)){seen.add(v);q.push([v,w+a]);}}
 }assert(done,s);
}
let checks=0;
for(const s of states)for(const t of states){assert(good(s+table[s]+'2'.repeat(d)+rev(table[t])+rev(t)));checks++;}
console.log(JSON.stringify({bans,goal,separator:d,stateCount:states.length,checkedPairs:checks,maxPad:Math.max(...Object.values(table).map(w=>w.length)),table},null,2));
