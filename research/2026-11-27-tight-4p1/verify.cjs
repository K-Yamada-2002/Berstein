'use strict';
const {createReadStream}=require('node:fs');
const {createInterface}=require('node:readline');
const {createHash}=require('node:crypto');
const assert=require('node:assert/strict');
const S=10n**34n,I=[1n,0n,0n,1n],Q=10n**12n, G=1000000n;
const sqrt=n=>{let l=0n,r=n+1n;while(r-l>1n){const m=(r+l)>>1n;if(m*m<=n)l=m;else r=m;}return l;};
const s2=sqrt(2n*S*S),s13=sqrt(13n*S*S), al=(11n*S+s13)/20n,au=al+1n,bl=(11n*S-s13-1n)/20n,bu=bl+1n;
const t0=s2-S,t1=t0+1n,off=11n*S/10n;
const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b,abs=a=>a<0n?-a:a;
const M=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const adj=([a,b,c,d])=>[d,-b,-c,a];
function mat(w){let a=1n,b=0n,c=0n,d=1n;for(let i=0;i<w.length;i++){const j=BigInt(w.charCodeAt(i)-48);[a,b,c,d]=[b,a+j*b,d,c+j*d];}return [a,b,c,d];}
const [A,B,U,V]=['12','21','12221','22112'].map(mat);
const R=[-10n,11n,0n,10n], F=[73n,-27n,100n,-37n];
assert.deepEqual(M(A,M(U,adj(A))),F);
assert.deepEqual(M(R,M(B,M(V,M(adj(B),adj(R))))),F.map(x=>-100n*x));
const dmin=100n*al-37n*S,dmax=100n*au-37n*S;
assert(770n*dmax*dmax<G*S*S&&G*S*S<771n*dmin*dmin);
const eps=75000n;assert(771n**2n*Q<8n*eps*G**2n);
const signOrder=[1,-1];
const bans=['131','2132','3132','2312','2313'];
assert.deepEqual(bans.map(w=>[...w].reverse().join('')).sort(),bans.slice().sort());
const pad=(w,n,b)=>w.slice(0,2)+b.repeat(n)+w.slice(2);
const banned=w=>bans.some(b=>(w+'2222').includes(b));
const cfMat=(w,lo=t0,hi=t1)=>{
 const [a,b,c,d]=mat(w);
 const x=S*(a*lo+b*S)/(c*lo+d*S),y=S*(a*hi+b*S)/(c*hi+d*S);
 return [min(x,y),max(x,y)+1n];
};
const cfFold=(w,lo=t0,hi=t1)=>{
 for(let i=w.length-1;i>=0;i--){const a=BigInt(w.charCodeAt(i)-48)*S;[lo,hi]=[S*S/(a+hi),(S*S+a+lo-1n)/(a+lo)];}
 return [lo,hi];
};
function guard(cf){
 const l=5n*S/19n,h=(19n*S+23n)/24n;
 for(const d of '123'){const [u,v]=cf(d,l,h); // fixed-point rounding can straddle J by one when the exact endpoint is 19/24
  assert(u>=l-1n&&v<=h+1n);
 }
 let cap=0n;
 for(const d of '123')for(const e of '123')for(const p of '123')for(const q of '123'){
  if(bans.some(b=>(e+d+'3'+p+q).includes(b)))continue;
  const H=3n*S+cf(d+e,l,h)[1]+cf(p+q,l,h)[1];cap=max(cap,H);
 }
 assert(cap*34155n<139957n*S+34155n*100n);
 // This slightly looser exact-decimal ceiling is sufficient for every recorded point.
 const guard=4097702n*S/1000000n;assert(cap<guard&&2n*S+2n*h<guard);
 const [a,b]=cf('12',l,h),[c,d]=cf('21',l,h);
 for(const x of [a,b,off-d,off-c])assert(8n*max(abs(x-al),abs(x-au))<x-bu);
 return guard;
}
const cap=22889n*S/10000000n; // radius 0.0022889
async function measure(file,mode,cf,guard){
 const text=createReadStream(file);
 const rl=createInterface({input:text,crlfDelay:Infinity});
 let prev=null,sign=-1,limits=[],cnt=0,worst=0n,nBad=0;
 const hash=createHash('sha256'),fault=[];
 for await(const row of rl){
  if(!row)continue;
  hash.update(row+'\n');
  assert.match(row,/^[+-] 12[12][123]* 21[12][123]*$/);
  const [sg,w,v]=row.split(' '), s=sg==='+'?0:1;
  assert(!banned(w)&&!banned(v));
  if(mode!=='physical')for(let n=1;n<=2;n++)assert(!banned(pad(w,n,'12221'))&&!banned(pad(v,n,'22112')));
  const a=mode==='first'?pad(w,1,'12221'):w,b=mode==='first'?pad(v,1,'22112'):v;
  const [x,X]=cf(a),[y,Y]=cf(b);
  let l=x+y-off,h=X+Y-off;
  // The first return reverses sign.
  if((s===1)!==(mode==='first'))[l,h]=[-h,-l];
  assert(l>0n&&h<(41n*S/10n)-guard);
  if(mode==='normalized'){
   const z=off-Y,Z=off-y, denHi=(X-bl)*(Z-bl),denLo=(x-bu)*(z-bu);
   assert(x>bu&&z>bu&&denLo>0n);
   l=13n*S*S*l/(100n*denHi);
   h=13n*S*S*h/(100n*denLo)+1n;
   assert(l>0n&&h<S/10000n);
  }
  if(s!==sign){
   assert(s===sign+1);
   if(prev)limits.at(-1).last=prev;
   limits.push({first:[l,h]});prev=null;sign=s;
  }
  if(prev){
   assert(prev[1]<l);
   const ratio=(Q*h+prev[0]-1n)/prev[0];
   worst=max(worst,ratio);
   if(ratio>=Q+100000000n){nBad++;fault.push([s,cnt,String(ratio)]);}
  }
  prev=[l,h];cnt++;
 }
 assert(sign===1);limits.at(-1).last=prev;
 return {rowCount:cnt,sha256:hash.digest('hex'),start:limits.map(x=>x.first[1]).reduce(max),end:limits.map(x=>x.last[0]).reduce(min),worst,nBad,fault:fault.slice(0,15)};
}
(async()=>{
 const dir=process.argv[2]??'.', prefix=process.argv[3]??'tighter', which=process.argv[4]??'both';
 for(const [name,cf] of [['matrix',cfMat],['fold',cfFold]]){
 if(which!=='both'&&which!==name)continue;
 const guardCeiling=guard(cf), [p,f,n]=await Promise.all(['physical','first','normalized'].map(m=>measure(dir+'/'+prefix+'-'+m+'.txt',m,cf,guardCeiling)));
 const lo=Q-eps,hi=Q+eps;
 const checks={
  enoughRadius:p.end>cap,
  PtoF:p.start<f.end&&f.start<p.end,
  FtoN:f.start*G**2n*hi**2n<770n**2n*n.end*Q**2n,
  NtoN:G*n.start*hi**2n<770n*n.end*lo**2n,
  ratio:p.worst<Q+100000000n&&f.worst<Q+100000000n&&n.worst*hi**2n<(Q+100000000n)*lo**2n,
 };
 console.log(JSON.stringify({method:name,p,f,n,checks},(_,x)=>typeof x==='bigint'?String(x):x));
 assert(Object.values(checks).every(Boolean));
 }
})().catch(e=>{console.error(e);process.exitCode=1;});
