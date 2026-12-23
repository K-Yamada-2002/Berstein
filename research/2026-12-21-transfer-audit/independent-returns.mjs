import {readFileSync as read} from 'node:fs';
import {gunzipSync} from 'node:zlib';
import {createHash} from 'node:crypto';
const raw=gunzipSync(read('research/2026-12-14-balanced-rational/pairs.txt.gz'));
const matrices=new Map();
function multiply([a,b,c,d],[e,f,g,h]) {
  return [a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h]
}
function matrix(w) {
  if (!matrices.has(w)) {
    let v=[1n,0n,0n,1n];
    for (const d of w) v=multiply(v,[0n,1n,1n,BigInt(d)]);
    matrices.set(w,v)
  }
  return matrices.get(w);
}
function jt([a,b,c,d]){return [a,c,b,d]}
function isSquare(n) {
  if(n<2n) return true;
  let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
  while(true){const y=(x+n/x)>>1n;if(y>=x)return n===x*x;x=y}
}
function disc([a,b,c,d]) {
  if([a,b,c,d].some(v=>v<=0n)||a*d-b*c!==1n)throw Error('non-positive or wrong determinant');
  return (a+d)**2n-4n;
}
function eq(l,r){return l.every((v,i)=>v===r[i])}
function anyNoSign(H,X,Y) {
  const [a,b,c,d]=multiply(jt(matrix(X)),multiply(H,matrix(Y)));
  const vals=[];
  for (const [x,p] of [[5n,19n],[19n,24n]]) for (const [y,q] of [[5n,19n],[19n,24n]]) vals.push(a*x*y+b*x*q+c*p*y+d*p*q);
  if(vals.every(v=>v>0n))return 1;
  if(vals.every(v=>v<0n))return -1;
  return 0;
}
function audit(n,m,u,v,a,b,c,d) {
  const h=multiply(jt(matrix(u)),multiply([0n,m,m,3n*m-n],matrix(v)));
  const A=a+a,B=b+b,C=c+c,D=d+d;
  const da=disc(matrix(A));
  for(let j=0;j<2;j++){
    const X=A.repeat(j)+C,Y=B.repeat(j)+D;
    for(const [s,t] of [[A,B],[X,Y]]){
      if(!eq(multiply(jt(matrix(s)),multiply(h,matrix(t))),h))throw Error('bad return');
      if(disc(matrix(s))!==disc(matrix(t)))throw Error('trace mismatch');
    }
    if(isSquare(da*disc(matrix(X))))continue;
    const p=anyNoSign(h,A.repeat(j+1),Y.repeat(j+1));
    const q=anyNoSign(h,X.repeat(j+1),B.repeat(j+1));
    if(!p||p!==-q)throw Error('no two signs');
    return [j,p];
  }
  throw Error('same quadratic field');
}
const gcd=(a,b)=>b===0n?a:gcd(b,a%b);
const universe=new Set();
for(let d=1n;d<=220n;d++){
  for(let n=(41n*d+9n)/10n;n*25n<=113n*d;n++)if(gcd(n,d)===1n)universe.add(n+'/'+d);
}
let counts=[0,0],negative=0;
for(const row of raw.toString('ascii').trim().split('\n')){
  const [q,kind,...words]=row.split(' ');
  let [n,d]=q.split('/').map(BigInt);
  if(!universe.delete(n+'/'+d))throw Error('duplicate or out of scope '+q);
  if(words.length!==6||words.some(w=>!/^[123]+$/.test(w)))throw Error('bad row');
  const [j,initial]=audit(n,d,...words);
  counts[j]++;
  negative+=initial<0;
}
if(universe.size)throw Error('missing rational');
const b=audit(41n,10n,'12','21','12221','22112','1221122','2212211');
let bad=false;
try{audit(41n,10n,'12','21','12221','22111','1221122','2212211')}catch{bad=true;}
if(!bad)throw Error('mutation was accepted');
console.log(JSON.stringify({sha256:createHash('sha256').update(raw).digest('hex'),counts,negative,binary41:b,mutationRejected:bad},null,2));
