/* Exact integer outer search in the full ternary language, with no forbidden-word assumptions.
   Unknown leaves are retained; an empty result is required for exclusion. */
import fs from 'node:fs';import assert from 'node:assert/strict';
const [file,kText,maxText,nText]=process.argv.slice(2),k=+kText,maxNodes=+maxText,maxDepth=+nText;
const j=JSON.parse(fs.readFileSync(file,'utf8'));assert(k>=0&&k<j.bins);
const S=1n<<256n, SS=S*S;
const r=s=>{const [a,b='1']=s.split('/');return [BigInt(a),BigInt(b)]};
const [a,b]=r(j.range[0]),[c,d]=r(j.range[1]),p=BigInt(j.bins), den=b*d*p;
const at=n=>a*d*p+(c*b-a*d)*BigInt(n);
assert(5n*at(k)>18n*den&&5n*at(k+1)<22n*den);
const U=at(k)*S/den-3n*S, V=(at(k+1)*S+den-1n)/den-3n*S;
const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b,abs=a=>a<0n?-a:a;
const stats={visited:0,disjoint:0,crop_pruned:0,poly_pruned:0,unknown:0,limit:0};
const box=([a,b,c,d])=>{
 const x=a+4n*b,y=c+4n*d,u=4n*a+5n*b,v=4n*c+5n*d;
 return x*v<u*y?[x*S/y,(u*S+v-1n)/v]:[u*S/v,(x*S+y-1n)/y];
};
const e=[1n,0n,0n,1n],m=[3n,1n,1n,0n];
const mul=([a,b,c,d],z)=>[b,a+b*z,d,c+d*z];
function clip(ps,t,sgn){
 const f=([x,y])=>sgn*(x+y-t),O=[];
 for(let i=0;i<ps.length;i++){
  const a=ps[i],b=ps[(i+1)%ps.length],u=f(a),v=f(b);
  if(u>=0n)O.push(a);
  if((u>0n&&v<0n)||(u<0n&&v>0n)){
   const d=u-v,n=(b[0]-a[0])*u,m=(b[1]-a[1])*u;
   assert(n%d===0n&&m%d===0n);
   O.push([a[0]+n/d,a[1]+m/d]);
  }
 }
 return O;
}
function polyReject(poly,p,q){
 const uv=([x,y])=>[p*S+q*x,q*(3n*S+y)-p*S],pts=poly.map(uv);
 for(let i=0;i<pts.length;i++){
  const [u,v]=pts[i],[w,z]=pts[(i+1)%pts.length],d=w-u,e=z-v;
  if(abs(u*v)>=SS)return false;
  if(d&&e){
   let den=2n*d*e,num=-(u*e+v*d);
   if(den<0n){den=-den;num=-num}
   if(0n<num&&num<den&&abs((u*den+d*num)*(v*den+e*num))>=SS*den*den)return false;
  }
 }
 return true;
}
function make(w,mat,C,rivals){return {w,mat,C,rivals,I:box(mat)}}
const root=make('',e,m,[]);
function kids(a){
 return a.kids??=(['1','2','3'].map(z=>{
  const N=BigInt(z),C=a.C;
  // C describes [3; already fixed digits before the new one].
  return make(a.w+z,mul(a.mat,N),[C[0]*N+C[1],C[0],C[2]*N+C[3],C[2]],
   z==='3'?[...a.rivals,[C[0],C[2],a.w.length+1]]:a.rivals);
 }));
}
const todo=[[root,root]],ends=[],control=[];
while(todo.length){
 const [a,b]=todo.pop(),X=a.I,Y=b.I;stats.visited++;
 if(X[0]+Y[0]>V||X[1]+Y[1]<U){stats.disjoint++;continue;}
 const x=[max(X[0],U-Y[1]),min(X[1],V-Y[0])],y=[max(Y[0],U-X[1]),min(Y[1],V-X[0])];
 let poly=null, rev=null, pruned=false;
 for(const [forward,rivals] of [[true,b.rivals],[false,a.rivals]]){
  const [i,j]=forward?[x,y]:[y,x];
  for(const [p,q,pos] of rivals){
   if((p*S+q*i[1])*max(abs(q*(3n*S+j[0])-p*S),abs(q*(3n*S+j[1])-p*S))<SS){
    stats.crop_pruned++; if(control.length<8)control.push({w:[a.w,b.w],offset:forward?pos:-pos,method:'crop'});
    pruned=true;break;
   }
   poly??=clip(clip([[x[0],y[0]],[x[1],y[0]],[x[1],y[1]],[x[0],y[1]]],U,1n),V,-1n);
   if(!poly.length||polyReject(forward?poly:(rev??=poly.map(([x,y])=>[y,x])),p,q)){
    stats.poly_pruned++;if(control.length<8)control.push({w:[a.w,b.w],offset:forward?pos:-pos,method:'poly'});
    pruned=true;break;
   }
  }
  if(pruned)break;
 }
 if(pruned)continue;
 if(stats.visited>=maxNodes || (a.w.length>=maxDepth&&b.w.length>=maxDepth)){
  stats.unknown++;if(stats.visited>=maxNodes)stats.limit++;
  if(ends.length<25)ends.push([a.w,b.w]);continue;
 }
 if(b.w.length>=maxDepth||(a.w.length<maxDepth&&X[1]-X[0]>=Y[1]-Y[0]))for(const z of kids(a))todo.push([z,b]);
 else for(const z of kids(b))todo.push([a,z]);
}
const exact=n=>[at(n).toString(),den.toString()].join('/');
console.log(JSON.stringify({window:[exact(k),exact(k+1)],stats,exclusion:stats.unknown===0,outer_only:true,maxDepth,budget:maxNodes,ends,control},null,2));
