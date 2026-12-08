import fs from 'node:fs';import assert from 'node:assert/strict';
const q=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const B=q.bans, A='123', legal=w=>B.every(b=>!w.includes(b));
const PS=[...new Set(B.flatMap(w=>Array.from({length:w.length+1},(_,i)=>w.slice(0,i))))].filter(w=>w&&legal(w)).sort((a,b)=>b.length-a.length||a.localeCompare(b));
const st=w=>PS.find(p=>w.endsWith(p));
const G=new Map(PS.map(p=>[p,[...A].flatMap(d=>legal(p+d)?[[d,st(p+d)]]:[])]));
assert([...G.values()].flat().every(([d,t])=>G.has(t)));
function reachable(s){let Q=[s],V=new Set(Q);for(const p of Q)for(const [,r]of G.get(p))if(!V.has(r)){Q.push(r);V.add(r)}return V;}
for(const p of PS)assert.equal(reachable(p).size,PS.length);
const rev=s=>[...s].reverse().join('');
const grows=(a,b,n)=>a+(b.repeat(Math.ceil(n/b.length)+1));
const [[a,b],[c,d]]=q.critical.find(v=>v.edge[0][0]==='R')? [q.critical.find(v=>v.edge[0][0]==='R').left,q.critical.find(v=>v.edge[0][0]==='R').right]:[[],[]];
assert([a,b,c,d].every(w=>typeof w==='string')&&b&&d);
const m=Math.max(...B.map(w=>w.length));
const outer=(a,b)=>grows(a,b,2*m).slice(0,a.length+2*m+b.length);
assert(legal(rev(outer(a,b))+'3'+outer(c,d)));
// Each forbidden window touching the mark, a transition out of a preperiod,
// or any cyclic offset of either periodic ray occurs in the checked word.
const f=(w,x)=>[...w].reduceRight(([a,b],d)=>[b,BigInt(d)*b+a],x);
const cmp=([a,b],[c,d])=>a*d-b*c, add=([a,b],[c,d])=>[a*d+c*b,b*d];
const side=(a,b)=>[f(grows(a,b,96).slice(0,96),[0n,1n]),f(grows(a,b,96).slice(0,96),[1n,1n])].sort((a,b)=>cmp(a,b)<0n?-1:1);
const L=side(a,b),R=side(c,d),lo=add([3n,1n],add(L[0],R[0])),hi=add([3n,1n],add(L[1],R[1]));
const D=10n**45n;
const floor=([a,b])=>(a*D/b).toString(), ceil=([a,b])=>((a*D+b-1n)/b).toString();
assert(cmp(lo,[4373473241262008878n,10n**18n])>0n);
assert(cmp(hi,[4373473241262008880n,10n**18n])<0n);
console.log(JSON.stringify({states:PS.length,stronglyConnected:true,bans:B,rays:[[a,b],[c,d]],pureArm:true,lowerScaled:floor(lo),upperScaled:ceil(hi),scale:String(D)}));
