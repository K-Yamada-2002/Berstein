import assert from 'node:assert/strict';
import fs from 'node:fs';
const [file]=process.argv.slice(2);
const S=10n**32n, q=s=>s.split('/').concat('1').slice(0,2).map(BigInt);
const lower=366n*S/1000n,upper=733n*S/1000n;
const rev=s=>[...s].reverse().join('');
function cf(w) {
 let lo=lower,hi=upper;
 for(const d of rev(w)){
   const [a,b]=[BigInt(d)*S+hi,BigInt(d)*S+lo];
   lo=S*S/a;hi=(S*S+b-1n)/b;
 }
 return [lo,hi];
}
for(const l of fs.readFileSync(file,'utf8').trim().split('\n')){
 const j=JSON.parse(l);const [p,t]=q(j.window[0]);
 let worst=0n;
 for(const x of j.roots){
   const [a,b]=x.root.split('/'),z=rev(a)+'3'+b;
   assert(/^[123]+$/.test(z)&&[...z].filter(c=>c==='3').length===2);
   const mark=a.length,i=[...z].findIndex((d,i)=>d==='3'&&i!==mark);
   assert(i-mark===x.rival_offset);
   const cap=3n*S+cf(rev(z.slice(0,i)))[1]+cf(z.slice(i+1))[1];
   assert(cap*t<p*S);
   if(cap>worst)worst=cap;
 }
 console.log(JSON.stringify({target:j.target,verified_roots:j.roots.length,worst_outward_cap_numerator:String(worst),scale:String(S)}));
}
