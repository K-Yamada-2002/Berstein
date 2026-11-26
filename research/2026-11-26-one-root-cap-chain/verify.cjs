'use strict';
const {readFileSync} = require('node:fs'), {join} = require('node:path');
const {createHash} = require('node:crypto'), {gunzipSync} = require('node:zlib');
const assert = require('node:assert/strict');
const buf=gunzipSync(Buffer.from(readFileSync(join(__dirname,'words.txt.gz.b64'),'utf8'),'base64'));
const sha256=createHash('sha256').update(buf).digest('hex');
assert.equal(sha256,'4433a3acb0397a11712daf5d987fab7aaed4c4262774abd4bf03b1f468856e96');
const rows=buf.toString('ascii').trimEnd().split('\n').map(line=>{
  assert.match(line,/^[123]{13,14} [123]{13,14}$/);
  const [a,b]=line.split(' ');
  assert.equal(a.length,b.length);
  return [a,b];
});
assert.equal(rows.length,13622);
const Q=10n**18n;
const cmp=([x,y],[r,s])=>x*s-y*r;
const add=([x,y],[r,s])=>[x*s+r*y,y*s];
const sub=([x,y],[r,s])=>[x*s-r*y,y*s];
const J=[[5n,19n],[19n,24n]], zero=[0n,1n], three=[3n,1n], delta=[1n,10n**10n];
const lo=[410194031n,100000000n],hi=[410194143n,100000000n];
const fromRat=([a,b],up)=>up?(Q*a+b-1n)/b:Q*a/b;
const rev=s=>[...s].reverse().join('');
const matrix=(p,J)=>{
  let a=1n,b=0n,c=0n,d=1n;
  for(const k of p){const x=BigInt(k);[a,b,c,d]=[b,a+x*b,d,c+x*d];}
  return J.map(([x,y])=>[a*x+b*y,c*x+d*y]).sort((a,b)=>Number(cmp(a,b)));
};
const fold=(p,J)=>{
  let [l,h]=J.map(fromRat);
  for(const k of rev(p)){const n=BigInt(k)*Q;[l,h]=[Q*Q/(n+h),(Q*Q+n+l-1n)/(n+l)];}
  return [[l,Q],[h,Q]];
};
function run(bound){
  const cap=bound('2'.repeat(14),J);
  const sum=(a,b,e)=>add(three,add(bound(a,cap)[e],bound(b,cap)[e]));
  let prev=lo,last=lo,worst=zero,maxCap=zero,competitors=0;
  for(const [a,b] of rows){
    const L=sum(a,b,0),H=sum(a,b,1), width=sub(H,prev);
    assert(cmp(L,last)>0n&&cmp(width,delta)<=0n&&cmp(H,hi)<0n);
    if(cmp(width,worst)>0n)worst=width;
    const w=rev(a)+'3'+b;
    for(let i=0;i<w.length;i++)if(i!==a.length&&w[i]==='3'){
      const U=sum(rev(w.slice(0,i)),w.slice(i+1),1);
      assert(cmp(U,L)<0n);competitors++;
      if(cmp(U,maxCap)>0n)maxCap=U;
    }
    prev=L;last=H;
  }
  const far=sub(hi,prev);
  assert(cmp(far,delta)<=0n);
  if(cmp(far,worst)>0n)worst=far;
  return {competitors,worstUnitsAt1e18:String(fromRat(worst,true)),offCenterUpper:Number(fromRat(maxCap,true))/Number(Q)};
}
assert(cmp([2n*24n+2n*19n,24n],lo)<0n);
const audits={matrix:run(matrix),fold:run(fold)};
assert.equal(audits.matrix.competitors,audits.fold.competitors);
console.log(JSON.stringify({sha256,certifiedRows:rows.length,audits},null,2));
