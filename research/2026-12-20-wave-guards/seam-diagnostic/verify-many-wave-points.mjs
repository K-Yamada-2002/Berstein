import fs from 'node:fs';
const bans='111312 12131 13121 1313 213111 21312 3131'.split(' ');
const add=([a,b],[c,d])=>[a*d+c*b,b*d];
const cmp=([a,b],[c,d])=>a*d-c*b;
const ordered=(p,q)=>cmp(p,q)<=0n?[p,q]:[q,p];
const min=(p,q)=>cmp(p,q)<=0n?p:q;
const max=(p,q)=>cmp(p,q)>=0n?p:q;
const width=([a,b],[c,d])=>[c*b-a*d,b*d];
// Evaluate the prefix in reverse by repeated x -> 1/(d+x).
function value(word, [p,q]){
  for(let i=word.length-1;i>=0;i--) [p,q]=[q,BigInt(word[i])*q+p];
  return [p,q];
}
const memo=new Map();
function outer(word){
  if(!memo.has(word))memo.set(word,ordered(value(word,[0n,1n]),value(word,[1n,1n])));
  return memo.get(word);
}

const sum=(a,b)=>add([3n,1n],add(a,b));
const decimal=str=>{
  const [p,q='']=str.split('.');
  return [BigInt(p+q),10n**BigInt(q.length)];
};
const scale=10n**39n,R=414213562373095048801688724209698078569n;
if(!((R+scale)**2n<2n*scale*scale&&2n*scale*scale<(R+scale+1n)**2n))
  throw Error('bad sqrt bracket');
const norm=([a,b])=>{let x=a,y=b;while(y)[x,y]=[y,x%y];return (a/x)+'/'+(b/x)};
const output=JSON.parse(fs.readFileSync(process.argv[2],'utf8')).map(({window,witness})=>{
  const [lo,hi]=window.map(decimal);
  const [left,right]=witness.arms;
  if(bans.some(w=>(left+'222222').includes(w)||(right+'222222').includes(w)))
    throw Error('illegal arm');
  const patch=[...left].reverse().join('')+'3'+right;
  if(patch!==witness.patch)throw Error('bad patch');
  const mark=left.length,r=witness.radius;
  const post=w=>ordered(value(w,[R,scale]),value(w,[R+1n,scale]));
  const x=post(left),y=post(right),center=x.map((v,i)=>sum(v,y[i]));
  const digit=i=>patch[i]??'2';
  let cap=[0n,1n];
  for(let j=-r-1;j<=patch.length+r;j++){
    if(j===mark)continue;
    const word=sg=>Array.from({length:r},(_,i)=>digit(j+sg*(i+1))).join('');
    const left=outer(word(-1)),right=outer(word(+1));
    cap=max(cap,add([BigInt(digit(j)),1n],add(left[1],right[1])));
  }
  if(cmp(cap,lo)>=0n||cmp(lo,center[0])>=0n||cmp(center[1],hi)>=0n)
    throw Error('bad point range or noncentral bound');
  if(norm(cap)!==witness.cap)throw Error('noncentral cap mismatch');
  return {window,arms:[left,right],cap:norm(cap),verified:true};
});
console.log(JSON.stringify(output,null,2));
