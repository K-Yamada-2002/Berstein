import fs from 'node:fs';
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
let lo,hi;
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

const decimal=str=>{
  const [p,q='']=str.split('.');
  return [BigInt(p+q),10n**BigInt(q.length)];
};
const out=JSON.parse(fs.readFileSync(process.argv[2],'utf8')).map(win=>{
  [lo,hi]=win.map(decimal);
  if(cmp(lo,hi)>=0n)throw Error('nonpositive window');
  return {window:win,checks:Object.fromEntries(roots.map(w=>[w,exclude(w)]))};
});
console.log(JSON.stringify(out,null,2));
