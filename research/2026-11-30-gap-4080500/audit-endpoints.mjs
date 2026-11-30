import fs from 'node:fs';
import assert from 'node:assert/strict';
// Independent exact calculation using dyadic interval reciprocals,
// original digits, and the full retained C++ collar windows.
const [side,tsv]=process.argv.slice(2);assert(['left','right'].includes(side));
const left=side==='left',S='123',D=2n**300n,loJ=D/4n,hiJ=(4n*D+4n)/5n;
const bounds=left?['408050002228256889','408050002228256891']:['408050004981743159','408050004981743161'];
const den=100000000000000000n, lower=BigInt(bounds[0]), upper=BigInt(bounds[1]);
const A=left?[
 ['12113311322311132311132','311132'],['21321331331333133313331','3331']
]:[
 ['12113311321132311132311','132311'],['21321331333133313331333','1333']
];
const rev=s=>[...s].reverse().join('');
const box=w=>{let a=loJ,b=hiJ;for(const x of rev(w)){
 const c=BigInt(x)*D;
 [a,b]=[D*D/(c+b),(D*D+c+a-1n)/(c+a)];
}return [a,b];};
const B=JSON.parse(fs.readFileSync(new URL('necessary-bans.json',import.meta.url)));
assert.equal(new Set(B).size,133);
assert(B.every(w=>B.includes(rev(w))));
for(const w of B){
 assert(w.length%2===1&&w.length<=15&&w[(w.length-1)/2]==='3');
 const i=(w.length-1)/2;
 const z=3n*D+box(rev(w.slice(0,i)))[0]+box(w.slice(i+1))[0];
 assert(z*den>upper*D);
}
const P=[...new Set(['',...B.flatMap(w=>Array.from({length:w.length},(_,i)=>w.slice(0,i)))])].sort((a,b)=>b.length-a.length);
const state=w=>P.find(s=>w.endsWith(s));
const good=w=>B.every(b=>!w.includes(b));
let live=P.filter(good);
const legal=(c,d)=>good(c+d)&&live.includes(state(c+d));
while(true){
 const tmp=live.filter(c=>[...S].some(d=>legal(c,d)));
 if(tmp.length===live.length)break;
 live=tmp;
}
const repeat=(a,n)=>(a[0]+a[1].repeat(n+1)).slice(0,n);
const ext=(pre,want)=>{
 let c=state(pre),p=want!==(pre.length%2===1),w=pre;
 const map=new Map();
 while(!map.has(c+'|'+p)){
  map.set(c+'|'+p,w.length);
  const d=[...(p?S:'321')].find(d=>legal(c,d));assert(d);
  w+=d;c=state(c+d);p=!p;
 }
 const n=map.get(c+'|'+p);
 return [w.slice(0,n),w.slice(n)];
};
const sum=(a,b)=>{
 const A=box(repeat(a,85)), B=box(repeat(b,85));return [3n*D+A[0]+B[0],3n*D+A[1]+B[1]];
};
const eq=(a,b)=>{const n=Math.max(a[0].length,b[0].length)+a[1].length*b[1].length;return repeat(a,n)===repeat(b,n);};
const known=sum(...A);
assert(known[0]*den>lower*D&&known[1]*den<upper*D);
const digits=n=>{let w='';for(let i=0;i<23;i++){w=String(n%3n+1n)+w;n/=3n;}assert(n===0n);return w;};
let count=0,equal=0,seen=new Set();
for(const row of fs.readFileSync(tsv,'utf8').trim().split(/\n/)){
 const [s,t]=row.split(/\s+/).map(BigInt), p=digits(s),q=digits(t);assert(!seen.has(p+' '+q));seen.add(p+' '+q);
 if(!good(rev(p)+'3'+q)||!live.includes(state(p))||!live.includes(state(q)))continue;
 const x=ext(p,left), y=ext(q,left);
 const v=sum(x,y);count++;
 if(eq(x,A[0])&&eq(y,A[1])||eq(x,A[1])&&eq(y,A[0])){equal++;continue;}
 assert(left?v[1]<known[0]:known[1]<v[0]);
}
assert(seen.size===(left?18:24)&&equal===2);
const R=30,maxPrefix=Math.max(...A.map(([u,v])=>u.length+v.length)),N=maxPrefix+R+2;
const W=rev(repeat(A[0],N+R))+'3'+repeat(A[1],N+R), center=N+R;
const high=(w,i)=>{
 assert(i>=R&&i+R<w.length);
 return BigInt(w[i])*D+box(rev(w.slice(i-R,i)))[1]+box(w.slice(i+1,i+R+1))[1];
};
for(let k=center-N;k<=center+N;k++)if(k!==center)assert(high(W,k)<known[0]);
const phases=A.map((a,i)=>{
 const [p,t]=a, survivors=[];
 for(let n=0;n<t.length;n++){
  const w=p+t.repeat(2*R)+t.slice(0,n);
  const z=w+'2'.repeat(2*R+1);
  if(Array.from({length:2*R},(_,i)=>w.length-R+i).every(j=>high(z,j)<known[0]))survivors.push(n);
 }
 return survivors;
});
assert(phases.every(x=>x.length>0));
console.log(JSON.stringify({side,necessaryBans:B.length,retainedRoots:seen.size,checked:count,winners:equal,validSeamPhases:phases}));
