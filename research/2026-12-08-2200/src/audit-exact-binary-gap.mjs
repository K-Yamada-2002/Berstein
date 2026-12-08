import fs from 'node:fs';import assert from 'node:assert/strict';
const r=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const q=s=>{const [a,b='1']=s.split('/');return [BigInt(a),0n,BigInt(b)]};
const sign=a=>a>0n?1:a<0n?-1:0;
function add([a,b,c],[d,e,f]){return norm([a*f+d*c,b*f+e*c,c*f]);}
function norm([a,b,c]){
 if(c<0n){a=-a;b=-b;c=-c;}
 assert(c>0n);
 const abs=a=>a<0n?-a:a;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b];}return a;}
 const g=gcd(gcd(a,b),c);return [a/g,b/g,c/g];
}
function cmp([a,b,c],[d,e,f]){
 const x=a*f-d*c,y=b*f-e*c;
 if(!x||!y||sign(x)===sign(y))return sign(x)||sign(y);
 return sign(x)*sign(x*x-3n*y*y);
}
function f(w,[a,b,c]){
 for(let i=w.length-1;i>=0;i--){
  const x=BigInt(w[i])*c+a;
  [a,b,c]=norm([c*x,-c*b,x*x-3n*b*b]);
 }
 return [a,b,c];
}
function range(w){
 const x=[{value:f(w,[-1n,1n,2n]),period:'21'},{value:f(w,[-1n,1n,1n]),period:'12'}];
 return x.sort((a,b)=>cmp(a.value,b.value));
}
const width=([x,y])=>add(y.value,[-x.value[0],-x.value[1],x.value[2]]);
const sum=(a,b)=>add([3n,0n,1n],add(a.value,b.value));
const l=q(r.lower),h=q(r.upper);const Q=[r.root];let n=0,left=null,right=null;
assert(r.root.length===2&&r.root.every(x=>/^[12]*$/.test(x)));
while(Q.length){
 assert(++n<400000);
 const w=Q.pop(),u=range(w[0]),v=range(w[1]),lo=sum(u[0],v[0]),hi=sum(u[1],v[1]);
 if(cmp(hi,l)<0){
  if(!left||cmp(hi,left.value)>0)left={value:hi,arms:w,period:[u[1].period,v[1].period]};
  continue;
 }
 if(cmp(lo,h)>0){
  if(!right||cmp(lo,right.value)<0)right={value:lo,arms:w,period:[u[0].period,v[0].period]};
  continue;
 }
 const i=cmp(width(u),width(v))>=0?0:1;
 for(const d of '12'){const z=[...w];z[i]+=d;Q.push(z);}
}
assert(left&&right);
assert(cmp(left.value,l)<0&&cmp(right.value,h)>0);
for(const p of [left,right]){p.value=p.value.map(String);}
console.log(JSON.stringify({root:r.root,nodes:n,left,right,basis:'(a + b sqrt(3))/c'}));
