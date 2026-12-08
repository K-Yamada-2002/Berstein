import fs from 'node:fs';import assert from 'node:assert/strict';
const t=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const rat=s=>{const [a,b='1']=s.split('/');return [BigInt(a),BigInt(b)]};
const cmp=([a,b],[c,d])=>a*d-b*c, add=([a,b],[c,d])=>[a*d+c*b,b*d];
const minus=(r,[a,b])=>add(r,[-a,b]);
const lo=rat(t.lower),hi=rat(t.upper);
assert(cmp(lo,hi)<0n&&t.root.every(w=>/^[12]+$/.test(w)));
function cf(s,x){for(let i=s.length-1;i>=0;i--){const d=BigInt(s[i]);x=[x[1],d*x[1]+x[0]]};return x}
function hull(w){const a=cf(w,[0n,1n]),b=cf(w,[1n,1n]);return cmp(a,b)<0n?[a,b]:[b,a]}
const width=([a,b])=>minus(b,a);const st=[t.root];let visits=0,bl=0,bh=0,L=null,H=null;
while(st.length){
 assert(++visits<=250000);
 const w=st.pop(),x=hull(w[0]),y=hull(w[1]),left=add([3n,1n], add(x[0],y[0])),right=add([3n,1n], add(x[1],y[1]));
 if(cmp(right,lo)<0n){++bl;if(!L||cmp(L,right)<0n)L=right;continue;}
 if(cmp(hi,left)<0n){++bh;if(!H||cmp(H,left)>0n)H=left;continue;}
 const i=cmp(width(x),width(y))>=0n?0:1;
 for(const d of '12'){const z=[...w];z[i]+=d;st.push(z)}
}
assert(bl&&bh&&cmp(L,lo)<0n&&cmp(hi,H)<0n);
console.log(JSON.stringify({...t,status:'verified restricted binary gap box',visits,below:bl,above:bh,strict_separation:[L.map(String).join('/'),H.map(String).join('/')]}));
