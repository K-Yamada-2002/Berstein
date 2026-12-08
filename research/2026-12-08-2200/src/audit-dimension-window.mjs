import fs from 'node:fs';import assert from 'node:assert/strict';
const parse=p=>fs.readFileSync(p,'utf8').trim().split('\n').map(JSON.parse);
const cmp=([a,b],[c,d])=>a*d-b*c;
const plus=([a,b],[c,d])=>[a*d+b*c,b*d];
const rational=s=>{const [a,b='1']=s.split('/');return [BigInt(a),BigInt(b)]};
const dec=s=>{const [a,b='']=s.split('.');return [BigInt(a+b),10n**BigInt(b.length)]};
const cf=(w,e)=>[...w].reverse().reduce(([a,b],d)=>[b,BigInt(d)*b+a],e);
const trio=[3n,1n];const _dir=(a,b)=>cmp(a,b)<=0n?[a,b]:[b,a];
const C=new Map(parse(process.argv[2]).map(x=>[x.rank,x.certificate]));
const [path,guardDir,lo_,hi_]=process.argv.slice(3);
const lo=dec(lo_),hi=dec(hi_);
for(const row of parse(path)) {
 if(!row.found)continue;
 const G=JSON.parse(fs.readFileSync(guardDir+'/'+row.rank+'.proposed.json'));
 const H=JSON.parse(fs.readFileSync(guardDir+'/'+row.rank+'.verified.json'));
 assert(H.passed&&cmp(dec(H.exact_range[1]),lo)<0n);
 assert.deepEqual(row.bans,G.bans);assert.deepEqual(row.marked_entry,G.root);
 const b=row.bans,W=Math.max(...b.map(w=>w.length))-1;
 const legal=w=>b.every(p=>!w.includes(p)),suffix=w=>w.slice(-W);
 let w=[''];for(let i=0;i<W;i++)w=w.flatMap(x=>[...'123'].map(a=>x+a).filter(legal));
 let S=new Set(w);
 function choices(q){return [...'123'].filter(d=>legal(q+d)&&S.has(suffix(q+d)))}
 for(;;){const s=new Set([...S].filter(q=>choices(q).length));if(s.size===S.size)break;S=s}
 function hull(x){
  assert(legal(x)&&S.has(suffix(x)));
  return [false,true].map(upper=>{
   let s=suffix(x),w=x;
   for(let i=0;i<93;i++){
    const z=choices(s);assert(z.length);const e=upper===(w.length%2===0)?z[0]:z.at(-1);
    w+=e;s=suffix(s+e);
   }
   const y=_dir(cf(w,[0n,1n]),cf(w,[1n,1n]));return y[Number(upper)];
  });
 }
 const [x,y]=row.cylinders;const [a,bx]=hull(x),[c,d]=hull(y);
 const interval=[plus(trio,plus(a,c)),plus(trio,plus(bx,d))];
 assert(cmp(interval[0],lo)>0n&&cmp(interval[1],hi)<0n);
 assert(cmp(interval[0],rational(row.box[0]))>=0n&&cmp(interval[1],rational(row.box[1]))<=0n);
 const m=C.get(row.rank);
 for(let i=0;i<2;i++){
  const u=row.profiles[i];assert(legal(u.prefix)&&u.prefix.startsWith(row.cylinders[i])&&row.cylinders[i].startsWith(G.root[i]));
  const S=m.contexts;const j=S.indexOf(u.state);assert(j>=0&&suffix(u.prefix)===u.state);
  assert(u.loop_length===u.blocks*m.block);
  const q0=S.map((_,x)=>x===j?1n:0n);let q=q0;const U=200n*BigInt(m.unit),Z=m.matrix.map(z=>z.map(y=>199n*BigInt(y)));
  for(let k=0;k<u.blocks;k++)q=S.map((_,i)=>q.reduce((a,b,j)=>a+b*Z[j][i],0n));
  assert(q[j]>U**BigInt(u.blocks));
  assert(String(q[j]*10n**9n/U**BigInt(u.blocks))===u.return_lower_1e9);
 }
 console.log(JSON.stringify({rank:row.rank,cut:[lo_,hi_],interval:row.box,loop_lengths:row.profiles.map(x=>x.loop_length),verified:true}));
}
