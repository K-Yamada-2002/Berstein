import fs from 'node:fs';
import assert from 'node:assert/strict';
const root=process.argv[2];
const get=n=>JSON.parse(fs.readFileSync(root+'/'+n+'.json','utf8'));
const P=get('proof-exact'),W=get('proof-exceptions-python').bans,G=get('gaps').gaps;
const R=s=>s.split('/').map(BigInt);
const cmp=([a,b],[c,d])=>a*d-c*b;
const sum=([a,b],[c,d])=>[a*d+b*c,b*d];
const mul=([a,b],[c,d])=>[a*c,b*d];
const div=([a,b],[c,d])=>[a*d,b*c];
const sub=(x,[a,b])=>sum(x,[-a,b]);
const plus3=(x,y)=>sum([3n,1n],sum(x,y));
function coeffs(s){
 let a=1n,b=0n,c=0n,d=1n;
 for(const t of s){const i=BigInt(t);[a,b,c,d]=[b,a+i*b,d,c+i*d];}
 return [a,b,c,d];
}
function box([a,b,c,d]){
 const x=[a+4n*b,c+4n*d], y=[4n*a+5n*b,4n*c+5n*d];
 return cmp(x,y)<0n?[x,y]:[y,x];
}
let dominated=0;
function children(w,B,M){
 const [a,b,c,d]=M;
 const A=[];
 for(const i of '123'){
  const t=w+i;
  if(B.some(z=>('3'+t).endsWith(z)))continue;
  const k=BigInt(i), C=[b,a+k*b,d,c+k*d];
  A.push([t,C,box(C)]);
 }
 A.sort((a,b)=>cmp(a[2][0],b[2][0])<0n?-1:1);
 for(let j=1;j<A.length;++j){assert(cmp(A[j-1][2][1],A[j][2][0])<0n);++dominated;}
 assert(A.length);
 return A;
}
function extreme(s,B,hi,remove=0){
 let t=s,M=coeffs(s);
 for(let i=0;i<240;++i){
  const A=children(t,B,M); [t,M]=hi?A.at(-1):A[0];
 }
 return remove?box(coeffs(t.slice(remove))):box(M);
}
function side(name,n,j,B){
 const [w,period]=P[name], path=w+period.repeat(n)+period.slice(0,j);
 // Start at the certified fixed prefix; everything shorter is not an element
 // of this one-sided set. Earlier legal alternatives are ordered below.
 for(let q=w.length;q<path.length;++q){
  const p=path.slice(0,q),A=children(p,B,coeffs(p));
  assert(A.at(-1)[0]===path.slice(0,q+1));
 }
 const A=children(path,B,coeffs(path));assert(A.at(-1)[0]===path+period[j]&&A.length>=2);
 return [extreme(A.at(-1)[0],B,true),extreme(A.at(-1)[0],B,false),extreme(A.at(-2)[0],B,true)];
}
for(const g of G){
 const [a,u,v]=side('left',g.n,g.j,W.map(x=>[...x].reverse().join('')));
 const [b,y,z]=side('right',g.m,g.k,W);
 const x=R(g.lower),h=R(g.upper);
 assert(cmp(plus3(a[1],z[1]),x)<0n&&cmp(plus3(b[1],v[1]),x)<0n&&cmp(h,plus3(u[0],y[0]))<0n);
}

const ratioChecks=[];
for(const [side,phase,B,bound]of [['left',2,W.map(x=>[...x].reverse().join('')),[314n,1000n]],['right',3,W,[631n,1000n]]]){
 const [p0,q]=P[side], p=p0+q.repeat(10), t=p+q.slice(0,phase), A=children(t,B,coeffs(t));
 const l=Math.max(...B.map(x=>x.length));assert(q.length%2===0&&p.slice(-l)===(p+q).slice(-l));
 const [a,b,c]=[extreme(A.at(-1)[0],B,true,p.length),extreme(A.at(-1)[0],B,false,p.length),extreme(A.at(-2)[0],B,true,p.length)];
 const above=(x,y)=>cmp(x[0],y[1])>0n;
 const distance=(x,y)=>above(x,y)?[sub(x[0],y[1]),sub(x[1],y[0])]:[sub(y[0],x[1]),sub(y[1],x[0])];
 const bridge=distance(a,b), gap=distance(b,c);
 assert(bridge[0][0]>0n&&gap[0][0]>0n);
 const v=div(c[1],a[0]), fudge=cmp(v,[1n,1n])>0n?v:[1n,1n];
 assert(cmp(mul(div(bridge[1],gap[0]),fudge),bound)<0n);
 ratioChecks.push({side,phase,bound:bound.join('/')});
}
console.log(JSON.stringify({restricted_gaps_independently_checked:G.length,ordered_sibling_hull_comparisons:dominated,uniform_ratio_bounds:ratioChecks},null,2));
