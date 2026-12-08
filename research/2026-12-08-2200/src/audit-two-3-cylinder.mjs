import fs from 'node:fs';import assert from 'node:assert/strict';
const load=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const q=s=>{const [a,b='1']=s.split('/');return [BigInt(a),BigInt(b)]};
const t=load(process.argv[2]),w=load(process.argv[3]),n=Number(process.argv[4]??'18');
const [a,b]=[q(t.lower),q(t.upper)],p='2'.repeat(n);
assert(w.arms.length===2&&w.arms.every(s=>/^[123]+$/.test(s)));
const [u,v]=w.arms.map(s=>s+p);
const rev=s=>Array.from(s).reverse().join('');
const add=([a,b],[c,d])=>[a*d+c*b,b*d];
const cmp=([a,b],[c,d])=>a*d-b*c;
const cf=(w,x)=>[...w].reduceRight(([a,b],s)=>[b,BigInt(s)*b+a],x);
function bounds(w){
 const a=cf(w,[0n,1n]),b=cf(w,[1n,1n]);return cmp(a,b)<0n?[a,b]:[b,a];
}
function H(u,v){
 const x=bounds(u),y=bounds(v);
 return x.map((z,i)=>add([3n,1n],add(z,y[i])));
}
const P=rev(u)+'3'+v,js=[...P].map((s,i)=>s==='3'?i:-1).filter(i=>i>=0&&i!==u.length);
assert.equal(js.length,1);
const [l,h]=H(u,v),i=js[0],j=H(rev(P.slice(0,i)),P.slice(i+1))[1];
assert(cmp(a,l)<0n&&cmp(h,b)<0n&&cmp(j,a)<0n&&cmp([4n,1n],a)<0n);
// Other digits are 1 or 2, so their total height is <=4 on [0,1] tails.
// In periodic approximants repeat long truncations and join with binary digits.
// At each of the two 3s, the directed finite boxes remain as checked above.
const out=r=>r.map(String).join('/');
let T=0n,U=10n**12n;
for(let a=1n;a<3n;a++)for(let b=1n;b<3n;b++)for(let c=1n;c<3n;c++)
 T+=5n*U/(5n*(a*b*c+a+c)+4n*(a*b+1n));
assert(T>U); // sum of square roots of minimal three-digit derivatives on [1/4,4/5]
console.log(JSON.stringify({window:[t.lower,t.upper],root:w.arms,pad:n,enclosure:[out(l),out(h)],
 other3Upper:out(j),binaryBlock3Weight:T+'/'+U,pass:true}));
