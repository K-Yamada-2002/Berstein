import fs from 'node:fs';
import assert from 'node:assert/strict';
const D=1n<<48n;
const q=(x)=>{let [a,b='1']=String(x).split('/');return [BigInt(a),BigInt(b)]};
const cmp=([a,b],[c,d])=>{const z=a*d-b*c;return z<0n?-1:z>0n?1:0};
const g=(a,b)=>b?g(b,a%b):a;
function red(a,b){const d=g(a<0n?-a:a,b);return [a/d,b/d]}
const add=([a,b],[c,d])=>red(a*d+b*c,b*d);
const mul=([a,b],[c,d])=>red(a*c,b*d);
const div=([a,b],[c,d])=>red(a*d,b*c);
const neg=([n,d])=>[-n,d];
const sub=(x,y)=>add(x,neg(y));
const plus=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])];
const times=(a,b)=>a.map(x=>mul(x,b));
const show=([n,d])=>n+'/'+d;
const one=q(1), zero=q(0);
const F=(r,x)=>div(x,add(one,mul(r,x)));
const cf=(s,v)=>[...s].reduceRight(([n,d],x)=>[d,BigInt(x)*d+n],v);
function transform(I,S){
 const r=q(S.r),A=S.A.map(q),sign=q(S.par?-1:1);
 return I.flatMap(x=>A.map(a=>mul(sign,mul(mul(add(one,mul(r,a)),add(one,mul(r,a))),sub(F(r,x),F(r,a)))))).sort(cmp).filter((_,j)=>j===0||j===3);
}
const rows=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
for(const s of rows) {
 const T=[BigInt(s.target),D],R=[BigInt(s.ratio),D], Z=s.bounds;
 const parent=times(plus(transform(Z[0].B.map(q),Z[0]),times(transform(Z[1].B.map(q),Z[1]),R)),T);
 const grammar=(i,w)=>[s.bans,s.extra].every((A,j)=>!A.some(x=>(Z[i].contexts[j]+w).includes(x)));
 let stack=[['','']],v=0,end=[];
 while(stack.length){
  const a=stack.pop();v++;assert(v<=1000);
  const L=a.map((w,i)=>transform([q('5/19'),q('19/24')].map(x=>cf(w,x)).sort(cmp),Z[i]));
  L[1]=times(L[1],R);
  const h=plus(...L);
  const upperGap=sub(parent[0],h[1]),lowerGap=sub(h[0],parent[1]);
  if(cmp(upperGap,zero)>0||cmp(lowerGap,zero)>0){
   end.push({arms:a,signed_gap:show(cmp(upperGap,lowerGap)>0?upperGap:lowerGap)});
   continue;
  }
  const j=cmp(sub(L[0][1],L[0][0]),sub(L[1][1],L[1][0]))>=0?0:1;
  for(const d of '123'){const b=a.slice();b[j]+=d;if(grammar(j,b[j]))stack.push(b);}
 }
 console.log(JSON.stringify({geometry:s.geometry,visits:v,rejected_prefix_cells:end.length,relative_exclusion_only:true}));
}
