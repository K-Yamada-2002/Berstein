/* Independent finite-window replay with directed fixed-grid integers. */
import assert from 'node:assert/strict';
const [h,r,root,b]=process.argv.slice(2);
const [ta,tb='1']=h.split('/').map(BigInt);
const T=ta,D=BigInt(tb),R=Number(r);
assert(Number.isInteger(R)&&R>0&&D>0n);
const [left,right]=root.split('/');
const words=b.split(','),rev=w=>[...w].reverse().join('');
const legal=w=>words.every(v=>!w.includes(v));
assert(legal(rev(left))&&legal(right));
const S=1n<<60n,SS=S*S;
function next([l,u],d){
  const a=BigInt(d)*S+u,b=BigInt(d)*S+l;
  return [SS/a,(SS+b-1n)/b];
}
const J=[S/4n,(4n*S+4n)/5n];
assert([...('123')].every(d=>{const [a,b]=next(J,d);return a>=J[0]&&b<=J[1];}));
assert((2n*S+2n*J[1])*D<T*S);
const boxes=new Map([['',J]]);
function get(w){
 let r=boxes.get(w);
 if(r===undefined){
  r=next(get(w.slice(1)),w[0]);
  boxes.set(w,r);
 }
 return r;
}
const marked=new Map([[0,'3']]);
for(let k=0;k<left.length;k++)marked.set(-k-1,left[k]);
for(let k=0;k<right.length;k++)marked.set(k+1,right[k]);
const expected=new Set([
 '12121213111312121213/11131212121311131212',
 '11131212121311131212/12121213111312121213'
]);
const seen=new Set();
function evaluate(shift){
 const mark=shift!==null;let visits=0,ok=0;
 if(mark&&marked.has(shift)&&marked.get(shift)!=='3')return {position:shift,visits,ok};
 const at=shift??0;
 const known=k=>mark&&marked.has(k)?marked.get(k):'123';
 function possible(w,start){
  if(mark){
   for(let j=0;j<w.length;j++){
    const d=marked.get(j+start);
    if(d!==undefined&&w[j]!==d)return false;
   }
   if(start<=0&&start+w.length>0)return legal(w.slice(0,-start))&&legal(w.slice(1-start));
  }
  return legal(w);
 }
 const todo=[['','']];
 while(todo.length){
  const [p,q]=todo.pop();visits++;
  const [a,b]=get(p),[c,d]=get(q);
  if((3n*S+b+d)*D<=T*S){ok++;continue;}
  assert(visits<250000,JSON.stringify({shift,visits,failed:'budget'}));
  if(p.length===R&&q.length===R){
   const z=p+'/'+q;
   assert(!mark&&expected.has(z),JSON.stringify({shift,p,q,failed:'unexpected radius leaf'}));
   assert(!seen.has(z));seen.add(z);continue;
  }
  // Alternating balanced depths is independent of the primary width-based split.
  if(q.length===R||(p.length<R&&p.length<=q.length)){
   const j=at-p.length-1;
   for(const d of known(j))if(possible(d+rev(p)+'3'+q,j))todo.push([p+d,q]);
  }else{
   const j=at+q.length+1;
   for(const d of known(j))if(possible(rev(p)+'3'+q+d,at-p.length))todo.push([p,q+d]);
  }
 }
 return {position:shift,visits,ok};
}
const bulk=evaluate(null),near=[];
for(let j=-R;j<=R;j++)if(j)near.push(evaluate(j));
assert(seen.size===expected.size);
console.log(JSON.stringify({periodic_exception_leaves:[...seen].sort(),root:[left,right],radius:R,bans:words,threshold:h,bulk,near,passed:true}));
