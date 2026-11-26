// Direct verifier for the first mixed value admitting a 4. The greedy
// discovery program is not used. Every supplied cut is either proved
// by a local lower bound or follows from the four-block argument.
import assert from 'node:assert/strict';
import fs from 'node:fs';
const C=JSON.parse(fs.readFileSync(new URL('./certificate.json',import.meta.url),'utf8'));
const A='1234', J=[[1n,5n],[5n,6n]], T=[4498461955485n,10n**12n];
const D=10n**24n,lo=[4498461954488373330162667n,D],hi=[4498461954488373330162668n,D];
const X=C.prefix,Y=C.period, base=['14','41','24','42','343','444'];
const rev=w=>[...w].reverse().join('');
const cmp=([a,b],[c,d])=>a*d-b*c;
const sum=([a,b],[c,d])=>[a*d+b*c,b*d], add=(...t)=>t.reduce(sum);
const cf=(w,f)=>[...w].reduceRight(([a,b],d)=>[b,BigInt(d)*b+a],f);
const box=w=>J.map(x=>cf(w,x)).sort((a,b)=>cmp(a,b)<0n?-1:1);
const low=w=>box(w)[0], high=w=>box(w)[1];
const H=(l,r,c,s)=>add([BigInt(c),1n],box(l)[s],box(r)[s]);
const K=x=>add([4n,1n],x,cf('4',x));
const minimum=[29n,110n],rawEnd=[23n,29n];
assert(cmp(cf('3',rawEnd),minimum)===0n);
assert(cmp(cf('13',J[1]),rawEnd)===0n);
for(const d of ['1','2','3','4'])for(const z of J){
 const x=cf(d,z);assert(cmp(x,J[0])>=0n&&cmp(x,J[1])<=0n);
}
assert(cmp(add([4n,1n],J[0],cf('2',J[1])),T)>0n);
assert(cmp(add([4n,1n],minimum,minimum),T)>0n);
assert(cmp(add([4n,1n],minimum,cf('444',minimum)),T)>0n);
const [a,b]=minimum;
assert((a+2n*b)**2n>5n*b*b); // outside tails > sqrt(5)-2
const bans=C.cuts;
assert(new Set(bans).size===bans.length&&base.every(x=>bans.includes(x)));
for(const w of bans){
 assert(bans.includes(rev(w))&&w.length>=2);
 if(base.includes(w))continue;
 assert(w.length%2===1);
 const i=(w.length-1)/2;
 assert(cmp(H(rev(w.slice(0,i)),w.slice(i+1),w[i],0),T)>0n,'not a necessary cut '+w);
}
const legal=w=>bans.every(x=>!w.includes(x));
// Binary search for a certified upper ceiling of each outside tail.
// A single upper bound works on both arms since the larger tail gives
// at least 4+x+F_4(x) at its neighbouring 4.
let l=0n,r=2n**62n,bden=r;
while(r-l>1n){
 const x=(r+l)>>1n;
 if(cmp(K([x,bden]),T)>0n)r=x;else l=x;
}
assert(cmp(K([r,bden]),T)>0n);
let S=['3'],forced='3';
for(let k=0;k<16;k++){
 S=S.flatMap(w=>[...A].map(d=>w+d)).filter(w=>legal(rev(forced)+'44'+w)&&cmp(low(w),[r,bden])<0n);
 assert(S.length>0&&S.length<4000);
 forced=[...S[0]].slice(0,S[0].length).reduce((s,d,i)=>s.length===i&&S.every(t=>t[i]===d)?s+d:s,'');
}
assert(forced==='313121331131'&&X.startsWith(forced));
const endword=X+Y.repeat(18);
assert(cmp(K(low(endword)),lo)>0n&&cmp(K(high(endword)),hi)<0n&&cmp(hi,T)<0n);
const h=rev(forced)+'44';
assert(legal(h+X+Y.repeat(4)));
const Dfa=new Set(bans.flatMap(w=>[...w].map((_,k)=>w.slice(0,k))));
const maxLen=Math.max(...bans.map(w=>w.length));
let longest=0,deadTests=0;
function dead(prefix){
 let states=new Set([prefix.slice(1-maxLen)]);
 const seen=new Set();
 while(states.size){
  const next=new Set();
  for(const z of states){
   if(seen.has(z))return false; // conservatively do not certify an ambiguous branch
   seen.add(z);
   for(const d of A)if(legal(z+d))next.add((z+d).slice(1-maxLen));
  }
  states=next;
 }
 return true;
}
// A larger digit in an odd position or a smaller one in an even
// position would lower the continued fraction. Check those alternatives
// before the first difference, preserving the forced opposite core.
const s=X+Y.repeat(3);
assert(Y.length%2===0&&Y.length>=maxLen);
for(let i=1;i<s.length;i++)for(const d of A){
 if(i%2===0?d<=s[i]:d>=s[i])continue;
 const w=h+s.slice(0,i)+d;
 if(!legal(w))continue;
 deadTests++;
 assert(dead(w),'unexcluded improving first digit '+w);
}
// Check every phase at the two tails and all exceptional near-core
// positions, then check separately a periodic seam admitting 4s.
const R=18,W=X+Y.repeat(8),k=W.length;
const core=rev(W)+'44'+W;
let n=0;
for(let i=R;i<core.length-R;i++){
 if(i===k||i===k+1)continue;
 assert(cmp(H(rev(core.slice(i-R,i)),core.slice(i+1,i+R+1),core[i],1),lo)<0n);
 n++;
}
let selected=null;
for(let j=0;j<Y.length&&!selected;j++){
 const W=X+Y.repeat(4)+Y.slice(0,j);
 const V=rev(W)+'44'+W+'2'.repeat(2*R+1),J0=V.length;
 const z=V.repeat(3);
 let ok=true;
 for(let i=J0;i<2*J0&&ok;i++){
  if(i-J0===W.length||i-J0===W.length+1)continue;
  ok=cmp(H(rev(z.slice(i-R,i)),z.slice(i+1,i+R+1),z[i],1),lo)<0n;
 }
 if(ok)selected=[j,J0];
}
assert(selected!==null);
console.log({cuts:bans.length,forced,deadTests,noncentralChecks:n,periodicSeam:selected,bracket:[lo[0].toString(),hi[0].toString()]});
