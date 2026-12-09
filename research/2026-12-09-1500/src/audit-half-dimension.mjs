import fs from 'node:fs';import path from 'node:path';import assert from 'node:assert/strict';
const S=1n<<50n,W=1n<<52n, up=(a,b)=>(a+b-1n)/b, down=(a,b)=>a/b;
for(const file of process.argv.slice(2)){
 const a=JSON.parse(fs.readFileSync(file,'utf8')),seen=new Set;
 const matrices=JSON.parse(fs.readFileSync(path.join('combined',path.basename(file)),'utf8'));
 const keys=new Set(matrices.certified.map(c=>JSON.stringify(c.graph)));
 let count=[0,0];
 for(const [g,variant,n] of a){
  let token=JSON.stringify(g);assert(keys.has(token)&&!seen.has(token));seen.add(token);
  const D=new Map;
  for(const [i,d,j] of g){if(!D.has(i))D.set(i,[]);D.get(i).push([BigInt(d),j]);}
  for(const e of D.values())for(const [d,j]of e){assert(D.has(j));}
  let B=new Map([...D.keys()].map(i=>[i,[S/4n,up(4n*S,5n)]]));
  for(let i=0;i<(variant?12:0);i++){
   const Q=new Map;
   for(const [k,e]of D){
    let lo=S,hi=0n;
    for(const [d,j]of e){
     const [l,h]=B.get(j),x=down(S*S,d*S+h),y=up(S*S,d*S+l);
     if(x<lo)lo=x;if(y>hi)hi=y;
    }
    assert(lo>=B.get(k)[0]&&hi<=B.get(k)[1]);
    Q.set(k,[lo,hi]);
   }
   B=Q;
  }
  let v=new Map([...D.keys()].map(i=>[i,W]));
  for(let q=0;q<n;q++){
   const z=new Map;
   for(const [i,e]of D){
    let s=0n;
    for(const [d,j] of e)s+=up(W*S,d*S+B.get(j)[0])*v.get(j);
    z.set(i,up(s,W));
   }
   v=z;
  }
  assert([...v.values()].every(z=>z<W));
  count[variant]++;
 }
 console.log(JSON.stringify({file:path.basename(file),universal:count[0],state_specific:count[1],independent_boxes_under_half:seen.size}));
}
