import assert from 'node:assert/strict';
// Rational continuant evaluation independent of the reciprocal folds.
const q=(a,b=1)=>[BigInt(a),BigInt(b)];
const cmp=([a,b],[c,d])=>a*d-c*b;
const sort=(a,b)=>cmp(a,b)<0n?-1:cmp(a,b)>0n?1:0;
const J=[q(5,19),q(19,24)],K=[q(1,3),q(3,4)];
const add=([a,b],[c,d])=>[a*d+b*c,b*d];
const sum=(x,y)=>add(q(3),add(x,y));
const seq='123';
const rev=s=>[...s].reverse().join('');
function matrix(w) {
  let a=1n,b=0n,c=0n,d=1n;
  for (const v of w) [a,b,c,d]=[b,a+BigInt(v)*b,d,c+BigInt(v)*d];
  return [a,b,c,d];
}
function bounds(w,ends=J) {
  const [a,b,c,d]=matrix(w);
  return ends.map(([x,y])=>[a*x+b*y,c*x+d*y]).sort(sort);
}
for (const [alphabet,range] of [[seq,J],['12',K]]) for(const d of alphabet) {
  const b=bounds(d,range);
  assert(cmp(range[0],b[0])<=0n&&cmp(b[1],range[1])<=0n);
}
const B0=q(4235975,1000000),B1=q(4236318,1000000);
assert(cmp(add(q(2),add(J[1],J[1])),B0)<0n&&cmp(B1,q(22,5))<0n);
let pairs=[['','']],forced=[];
for(let k=0;k<7;k++){
  const next=new Map();
  for(const [a,b] of pairs) for(const d of seq) for(const e of seq) {
    const pair=[a+d,b+e].sort(),[l,r]=bounds(pair[0]),[u,v]=bounds(pair[1]);
    if(cmp(sum(l,u),B1)<=0n&&cmp(B0,sum(r,v))<=0n)next.set(pair.join('/'),pair);
  }
  pairs=[...next.values()];forced.push(pairs.length);
}
assert.deepEqual(pairs,[['1111111','1111111']]);
let words=['1111111'];
for(let k=0;k<6;k++) words=words.flatMap(w=>[...seq].filter(d=>!(w+d).endsWith('131')).map(d=>w+d));
const lo=q(423618809,100000000),hi=q(423618815,100000000);
const hulls=words.map(w=>bounds(w));let count=0;
for(let i=0;i<hulls.length;i++)for(let j=i;j<hulls.length;j++){
  const [[a,b],[c,d]]=[hulls[i],hulls[j]];
  assert(cmp(sum(b,d),lo)<0n||cmp(hi,sum(a,c))<0n);
  count++;
}
const ban=['1312','2131','1313','3131','1113111'];
const legal=w=>!ban.some(b=>w.includes(b));
assert(ban.every(w=>ban.includes(rev(w))));
function level(k){return k?level(k-1).flatMap(w=>[...seq].map(d=>w+d)):[''];}
let max=q(0);
for(const a of level(3))for(const b of level(3))if(legal(rev(a)+'3'+b)){
  const x=sum(bounds(a)[1],bounds(b)[1]);if(cmp(max,x)<0n)max=x;
}
assert(cmp(max,q(29774,7035))===0n&&cmp(max,q(4234,1000))<0n);
const floor=sum(bounds('1111111')[0],bounds('1111111')[0]);
assert(cmp(floor,q(3181,751))===0n&&cmp(q(4234,1000),floor)<0n);
const a='11111111311223',b='11111112113223',w=rev(a)+'3'+b;
assert(legal(a)&&legal(b)&&a.startsWith('1111111')&&b.startsWith('1111111'));
assert.equal([...w.matchAll(/(?=131)/g)].length,2);
const [p,r]=bounds(a,K),[s,t]=bounds(b,K), min=sum(p,s),top=sum(r,t);
assert(cmp(lo,min)<0n&&cmp(top,hi)<0n);
assert(cmp(min,q(2392525357n,564782607n))===0n&&cmp(top,q(5251781243n,1239742218n))===0n);
console.log(JSON.stringify({forced, words:words.length, pairs:count, exact:true}));
