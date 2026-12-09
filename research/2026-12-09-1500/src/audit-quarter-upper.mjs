import fs from 'node:fs';import path from 'node:path';import assert from 'node:assert/strict';
const S=1n<<50n,W=1n<<52n,up=(a,b)=>(a+b-1n)/b;
const read=f=>JSON.parse(fs.readFileSync(f,'utf8'));
const tok=JSON.stringify;
function root(n){
 if(n<2n)return n;
 let q=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 for(;;){const t=(q+n/q)/2n;if(t>=q)return q;q=t;}
}
const bound=(d,k)=>root((W*W*S**BigInt(k))/(d**BigInt(k)))+1n;
const prod=(l,c=0n,d=1n)=>l===0?bound(c*(S/4n)+d*S,3):[1n,2n,3n].reduce((s,x)=>s+prod(l-1,d,c+x*d),0n);
const test=JSON.parse(fs.readFileSync('quarter-upper.jsonl','utf8').split('\n')[0]);
assert(test.full_ternary&&prod(test.block)<W);
console.log(JSON.stringify({full_ternary_under_three_quarters:true,block:test.block}));

for(const f of process.argv.slice(2)){
 const name=path.basename(f), rows=read(f);
 const old=new Set([...read(path.join('half-certs',name)),...read(path.join('block-half-certs',name))].map(x=>tok(x[0])));
 const all=new Set(read(path.join('combined',name)).certified.map(z=>tok(z.graph)));
 let cnt=[0,0,0,0];
 for(const [g,l,n]of rows){
  assert(1<=l&&l<=4&&1<=n&&n<=14);
  assert(all.delete(tok(g))&&old.has(tok(g)));
  const A=new Map;
  for(const [i,a,j]of g){if(!A.has(i))A.set(i,[]);A.get(i).push([BigInt(a),j]);}
  let bounds=new Map([...A.keys()].map(i=>[i,[S/4n,up(4n*S,5n)]]));
  for(let k=0;k<10;k++){
   const U=new Map;
   for(const [i,e]of A){
    let u=S,v=0n;
    for(const [d,j]of e){
     const [a,b]=bounds.get(j),ll=S*S/(d*S+b),hh=up(S*S,d*S+a);
     if(ll<u)u=ll;if(hh>v)v=hh;
    }
    assert(u>=bounds.get(i)[0]&&v<=bounds.get(i)[1]);U.set(i,[u,v]);
   }
   bounds=U;
  }
  function branches(I,w,k){
   if(k===0){const [a,b,c,d]=I;assert(a*d-b*c===(l%2?-1n:1n));return [[w,bound(c*bounds.get(w)[0]+d*S,1)]]}
   return A.get(w).flatMap(([x,u])=>{
    // Multiply a continuant matrix on the right by [0,1;1,x].
    const [a,b,c,d]=I;return branches([b,a+b*x,d,c+d*x],u,k-1);
   });
  }
  const E=new Map([...A.keys()].map(i=>[i,branches([1n,0n,0n,1n],i,l)]));
  let v=new Map([...A.keys()].map(i=>[i,W]));
  for(let p=0;p<n;p++){
   const X=new Map;
   for(const [i,e]of E){let q=0n;for(const [j,c]of e)q+=c*v.get(j);X.set(i,up(q,W));}
   v=X;
  }
  assert([...v.values()].every(q=>q<W));cnt[l-1]++;
 }
 console.log(JSON.stringify({file:name,one:cnt[0],two:cnt[1],three:cnt[2],four:cnt[3],verified:cnt.reduce((x,y)=>x+y,0)}));
}
