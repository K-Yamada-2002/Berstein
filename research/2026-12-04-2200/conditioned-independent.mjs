/* Independent directed-integer test of root-local rivals on a target band. */
import assert from 'node:assert/strict';
const [h0,h1,n,root,b]=process.argv.slice(2),N=Number(n),Z=1n<<59n,Z2=Z*Z;
const frac=s=>{const a=s.split('/');return [BigInt(a[0]),a[1]?BigInt(a[1]):1n]};
const lo=frac(h0),hi=frac(h1),J=[Z/4n,(4n*Z+4n)/5n],B=b.split(',');
const [L,R]=root.split('/'),rev=w=>[...w].reverse().join('');
assert(lo[0]*hi[1]<hi[0]*lo[1]&&B.every(x=>B.includes(rev(x))));
const legal=w=>B.every(x=>!w.includes(x));
const gd=new Map([[0,'3']]);
for(const [w,s] of [[L,-1],[R,1]])for(let i=0;i<w.length;i++)gd.set(s*(i+1),w[i]);
const mem=new Map([['',J]]);
function cf(w){
 if(mem.has(w))return mem.get(w);
 const [l,h]=cf(w.slice(1)),d=BigInt(w[0])*Z,a=d+h,b=d+l;
 const q=[Z2/a,(Z2+b-1n)/b];mem.set(w,q);return q;
}
function height(p,q){
 const [x,y]=cf(p),[z,w]=cf(q);
 return [3n*Z+x+z,3n*Z+y+w];
}
function center(w,start){
 let p='',q='';
 function at(k){return w[k-start]??gd.get(k);}
 for(let j=1;at(-j);j++)p+=at(-j);
 for(let j=1;at(j);j++)q+=at(j);
 return height(p,q);
}
function check(j){
 const s=[[j,'','']];let visits=0,pruned=0;
 while(s.length){
  const [k,p,q]=s.pop();visits++;
  if(visits>100000)return {j,visits,passed:false,reason:'budget'};
  const a=k-p.length,w=rev(p)+'3'+q;
  if(w.split('').some((x,i)=>gd.has(a+i)&&gd.get(a+i)!==x))continue;
  if(0<=-a&&-a<w.length){
   if(!legal(w.slice(0,-a))||!legal(w.slice(1-a)))continue;
  }else if(!legal(w))continue;
  const [l,u]=center(w,a);
  if(u*lo[1]<lo[0]*Z||l*hi[1]>hi[0]*Z){pruned++;continue;}
  const [v,h]=height(p,q);
  if(h<=l||h*lo[1]<=lo[0]*Z)continue;
  if(p.length+q.length>=54)return {j,visits,passed:false,reason:'depth',p,q};
  if(p.length+(j>0?2:0)<=q.length+(j<0?2:0)){
   for(const d of '123')s.push([k,p+d,q]);
  }else for(const d of '123')s.push([k,p,q+d]);
 }
 return {j,visits,pruned,passed:true};
}
const out=[];
for(let j=-N;j<=N;j++)if(j!==0)out.push(check(j));
const ok=out.every(x=>x.passed);
console.log(JSON.stringify({root,threshold:[h0,h1],radius:N,out,passed:ok}));
if(!ok)process.exit(1);
