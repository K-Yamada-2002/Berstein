import fs from 'node:fs';import assert from 'node:assert/strict';
const rows=JSON.parse(fs.readFileSync(process.argv[2],'utf8')).guards;
const x=rows.find(w=>w.rank===21);
const a=[819999n,200000n],b=[820001n,200000n];
const cmp=([a,b],[c,d])=>a*d-b*c;
const add=([a,b],[c,d])=>[a*d+c*b,b*d];
function box(w){
 let p=[0n,1n],q=[1n,1n];
 for(const c of [...w].reverse()){const k=BigInt(c);p=[p[1],k*p[1]+p[0]];q=[q[1],k*q[1]+q[0]]}
 return cmp(p,q)<0n?[p,q]:[q,p]
}
let todo=[x.root],steps=0, left=null,right=null;
while(todo.length){
 assert(++steps<40000);
 const [p,q]=todo.pop(),[A,B]=box(p),[C,D]=box(q);
 const low=add([3n,1n],add(A,C)),high=add([3n,1n],add(B,D));
 if(cmp(high,a)<0n){if(!left||cmp(left,high)<0n)left=high;continue;}
 if(cmp(low,b)>0n){if(!right||cmp(low,right)<0n)right=low;continue;}
 const w=cmp(add(B,[-A[0],A[1]]),add(D,[-C[0],C[1]]))>=0n?0:1;
 for(const c of '123'){
  const z=(w?q:p)+c;
  if(x.bans.some(f=>z.endsWith(f)))continue;
  todo.push(w?[p,z]:[z,q]);
 }
}
const display=x=>x.map(String).join('/');
assert(left&&right&&cmp(left,a)<0n&&cmp(b,right)<0n);
console.log(JSON.stringify({rank:x.rank,bans:x.bans,root:x.root,steps,lower:display(left),upper:display(right),excluded:'entire observation box',verified:true}));
