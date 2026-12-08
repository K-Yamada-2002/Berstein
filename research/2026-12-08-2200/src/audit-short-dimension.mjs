import fs from 'node:fs';
import assert from 'node:assert/strict';
const rows=fs.readFileSync(process.argv[2],'utf8').trim().split('\n').map(JSON.parse);
function words(n){if(!n)return [''];return words(n-1).flatMap(w=>[...'123'].map(a=>w+a))}
function matrix(w){let a=1n,b=0n,c=0n,d=1n;for(const x of w)[a,b,c,d]=[b,a+BigInt(x)*b,d,c+BigInt(x)*d];return [a,b,c,d]}
function cmp(a,b,c,d){return a*d>b*c}
for(const row of rows){
 const {contexts:S,roots,block:k,matrix:M,unit:un,weights:T}=row.certificate;
 assert(k===2||k===3);const n=Math.max(...row.bans.map(w=>w.length))-1;
 const good=w=>row.bans.every(b=>!w.includes(b));const U=BigInt(un),v=T.map(BigInt);
 assert(v.every(x=>x>0n)&&S.every(x=>good(x)&&x.length===n));
 const ALL=words(n).filter(good);
 for(const w of roots) {
  assert(good(w));
  let N=new Set([w.slice(-n)]);
  for(let d=0;d<ALL.length;d++){const NN=new Set(N);for(const s of N)for(const x of '123')if(good(s+x))NN.add((s+x).slice(-n));N=NN}
  assert(S.some(s=>N.has(s)));
 }
 const expected=[];
 let witness;
 for(const s of S){
  const r=Array(S.length).fill(0n);
  for(const w of words(k)){
   let x=s, valid=true;
   for(const q of w){if(!good(x+q)||!S.includes((x+q).slice(-n))){valid=false;break;}x=(x+q).slice(-n)}
   if(!valid)continue;
   const [, , c,d]=matrix(w);r[S.indexOf(x)]+=5n*U/(5n*d+4n*c);
  }
  const num=r.reduce((acc,x,j)=>acc+x*v[j],0n),den=U*v[expected.length];
  assert(5n**6n*200n**2000n>19n**6n*199n**2000n);
  assert(num*199n>den*200n);
  if(!witness||cmp(...witness,num,den))witness=[num,den];
  expected.push(r);
 }
 assert.deepEqual(expected,M.map(z=>z.map(BigInt)));
 const [rn,rd]=row.certificate.multiplier_lower.split('/').map(BigInt);
 assert(rn*witness[1]===rd*witness[0]);
 console.log(JSON.stringify({rank:row.rank,k,dim_lower:'1001/2000',strict_mass_gain_at_half:String(witness[0])+'/'+String(witness[1]),verified:true}));
}
