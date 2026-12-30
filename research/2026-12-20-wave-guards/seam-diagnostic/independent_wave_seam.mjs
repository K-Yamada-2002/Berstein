// Exact independent checker: raw bans + unrestricted [0,1] residuals.
// It uses no greedy tail extremum or chart data.
const bans='111312 12131 13121 1313 213111 21312 3131'.split(' ');
const roots='11211/12113 11211/12112 11211/1211111 1231/11112 1233/11112 11211/12121'.split(' ');
const add=([a,b],[c,d])=>[a*d+c*b,b*d];
const cmp=([a,b],[c,d])=>a*d-c*b;
const ordered=(p,q)=>cmp(p,q)<=0n?[p,q]:[q,p];
const min=(p,q)=>cmp(p,q)<=0n?p:q;
const max=(p,q)=>cmp(p,q)>=0n?p:q;
const width=([a,b],[c,d])=>[c*b-a*d,b*d];
const lo=[430001n,100000n], hi=[21500059n,5000000n];
const want=[lo,hi];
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
function exclude(root){
  const work=[root.split('/')];
  let visited=0, disjoint=0, illegal=0, maxDepth=0;
  while(work.length){
    const [a,b]=work.pop();
    if(++visited>100000 || a.length+b.length>70)throw Error('not resolved');
    if(bans.some(w=>a.includes(w)||b.includes(w))){illegal++;continue;}
    const [l,h]=outer(a),[x,y]=outer(b);
    maxDepth=Math.max(maxDepth,a.length+b.length);
    if(cmp(sum(h,y),lo)<0n||cmp(sum(l,x),hi)>0n){disjoint++;continue;}
    const left=cmp(width(l,h),width(x,y))>=0n;
    for(const d of '123')work.push(left?[a+d,b]:[a,b+d]);
  }
  return {visited,disjoint,illegal,maxDepth};
}
const left='12111111133',right='11213222';
const patch=[...left].reverse().join('')+'3'+right;
if(bans.some(w=>left.includes(w)||right.includes(w)||
                (left+'222222').includes(w)||(right+'222222').includes(w)))throw Error('illegal arm');
const t=10n**39n,R=414213562373095048801688724209698078569n;
if(!((R+t)**2n<2n*t*t&&2n*t*t<(R+t+1n)**2n))throw Error('bad sqrt bracket');
let center=ordered(value(left,[R,t]),value(left,[R+1n,t]));
let second=ordered(value(right,[R,t]),value(right,[R+1n,t]));
center=center.map((v,i)=>sum(v,second[i]));
const mark=left.length,r=19;
const digit=i=>patch[i]??'2';
let cap=[0n,1n];
for(let j=-r-1;j<=patch.length+r;j++){
  if(j===mark)continue;
  const word=sg=>Array.from({length:r},(_,i)=>digit(j+sg*(i+1))).join('');
  const left=outer(word(-1)),right=outer(word(+1));
  cap=max(cap,add([BigInt(digit(j)),1n],add(left[1],right[1])));
}
if(cmp(cap,lo)>=0n||cmp(lo,center[0])>=0n||cmp(center[1],hi)>=0n)
  throw Error('bad range or noncentral bound');
const reduce=([a,b])=>{let x=a,y=b;while(y)[x,y]=[y,x%y];return (a/x)+'/'+(b/x)};
console.log(JSON.stringify({roots:Object.fromEntries(roots.map(w=>[w,exclude(w)])),
    patch,noncentralCap:reduce(cap),center:center.map(reduce),
    verifiedExclusion:true,verifiedWitness:true},null,2));
