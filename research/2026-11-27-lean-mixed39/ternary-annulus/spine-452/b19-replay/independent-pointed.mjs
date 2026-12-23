// Independently check every encoded leaf and report which branch handles it.
// This audit is not relied on by the Lean implication.
import fs from 'node:fs';
import assert from 'node:assert/strict';
const [pointFile,bulkFile] = process.argv.slice(2);
const forced = [...'33111312132']; // [-5,+5] in increasing index order
const bans='1313,3131,21312,311131213,312131113,131212131,3121213,13111312121213,31113121212131113121212,1312121213111312121'.split(',');
const reverse = s=>[...s].reverse().join('');
const rev = bans.map(reverse);
const exceptionA=('12121213'+'2313'.repeat(6)).slice(0,24);
const exceptionB='11131212121213'.repeat(3).slice(0,24);
const cutoffNum=437347324126200887870633421106n, cutoffDen=100000000000000000000000000000n;
function boxUpper(w){
  // For a fixed tail prefix, determinant alternates sign. Choose the
  // appropriate end of [1/4,4/5] before performing Möbius composition.
  let a=w.length%2?1n:4n, b=w.length%2?4n:5n;
  for(let i=w.length-1;i>=0;i--) [a,b]=[b,BigInt(w[i])*b+a];
  return [a,b];
}
let report={bound:0,exception:0,mismatch:0,illegal:0};
function accept(t,k,neg){
  let offset=0;
  function walk(l,r){
    const c=t[offset++];
    assert(Math.max(l.length,r.length)<=32);
    if(c==='L'||c==='R'){
      for(const d of '123') if(c==='L')walk(l+d,r); else walk(l,r+d);
      return;
    }
    assert.equal(c,'.');
    const w=reverse(l)+'3'+r;
    const x = k==null ? (neg?rev:bans).some(b=>w.includes(b)) : (()=>{
      const lo=k-l.length, seam=-lo;
      for(let i=0;i<w.length;i++){
        const at=lo+i+5;
        if(at>=0&&at<forced.length&&forced[at]!==w[i]){
          report.mismatch++;
          return 'mismatch';
        }
      }
      return rev.some(b=>w.substring(0,Math.max(0,seam)).includes(b))||
        bans.some(b=>w.substring(Math.max(0,seam+1)).includes(b));
    })();
    if(x==='mismatch')return;
    if(x){report.illegal++;return;}
    if(k===null || Math.abs(k)>24){
      const [a,b]=neg?[exceptionB,exceptionA]:[exceptionA,exceptionB];
      if(l.startsWith(a)&&r.startsWith(b)){report.exception++;return;}
    }
    const [a,b]=boxUpper(l),[x0,y]=boxUpper(r);
    assert((3n*b*y+a*y+x0*b)*cutoffDen<=cutoffNum*b*y, JSON.stringify({k,l,r}));
    report.bound++;
  }
  walk('','');
  assert.equal(offset,t.length);
}
const cases=[...fs.readFileSync(pointFile,'utf8').matchAll(/\((-?\d+), "([.LR]+)"\)/g)]
  .map(m=>[Number(m[1]),m[2]]);
assert.deepEqual(cases.map(([i])=>i), Array.from({length:65},(_,i)=>i-32).filter(Boolean));
for(const [k,t] of cases)accept(t,k,k<0);
const bulk=fs.readFileSync(bulkFile,'utf8');
accept(bulk.match(/def fw := "([.LR]+)"/)[1],null,false);
accept(bulk.match(/def bw := "([.LR]+)"/)[1],null,true);
console.log(JSON.stringify({...report,pointed:cases.length,bulk:2}));
