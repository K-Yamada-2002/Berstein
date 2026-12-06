import fs from 'node:fs';import assert from 'node:assert/strict';
const [f,p]=process.argv.slice(2),j=JSON.parse(fs.readFileSync(f,'utf8'));
const rat=s=>{const a=s.split('/');return [BigInt(a[0]),BigInt(a[1]??'1')];};
const add=([a,b],[c,d])=>[a*d+b*c,b*d],sub=([a,b],[c,d])=>[a*d-b*c,b*d],lt=([a,b],[c,d])=>a*d<b*c;
const l=rat(j.range[0]),h=rat(j.range[1]),span=sub(h,l),bins=BigInt(j.bins);
const at=i=>add(l,[span[0]*BigInt(i),span[1]*bins]);
const S=10n**34n;
function cf_bounds(w){
 let a=1n,b=0n,c=0n,d=1n;
 for(const q of w+'2'.repeat(48)){const z=BigInt(q);[a,b,c,d]=[b,a+b*z,d,c+d*z];}
 const x=[a+4n*b,c+4n*d], y=[4n*a+5n*b,4n*c+5n*d];return lt(x,y)?[x,y]:[y,x];
}
const rows=fs.readFileSync(p,'utf8').trim().split('\n');assert(rows.length===j.witnesses);
let prev=[(l[0]*S)/l[1],S],max=[0n,S];const ids=new Set();
for(const row of rows){
 const [s,...w]=row.trim().split(' '),i=Number(s);
 assert(Number.isSafeInteger(i)&&0<=i&&i<j.bins&&!ids.has(i));
 ids.add(i);
 w.forEach((u,k)=>{assert(u.startsWith(j.root[k])&&/^[123]+$/.test(u));for(const ban of j.bans)assert(!(u+'2'.repeat(48)).includes(ban));});
 const [u,v]=w.map(cf_bounds);
 const lo=add([3n,1n],add(u[0],v[0])),hi=add([3n,1n],add(u[1],v[1]));
 assert(lt(at(i),lo)&&lt(hi,at(i+1)));
 const bound=sub([(hi[0]*S+hi[1]-1n)/hi[1],S],prev);
 assert(!lt(bound,[0n,1n]));
 if(lt(max,bound))max=bound;
 prev=[lo[0]*S/lo[1],S];
}
const last=sub([(h[0]*S+h[1]-1n)/h[1],S],prev);if(lt(max,last))max=last;
const missing=Array.from({length:j.bins},(_,i)=>i).filter(i=>!ids.has(i));assert.deepEqual(missing,j.missing);
console.log(JSON.stringify({verified:true,exact_bound:max[0]+'/'+max[1],gap_upper:Number(max[0])/Number(max[1]),distinct_rows:ids.size,range:j.range,missing_count:missing.length},null,2));
