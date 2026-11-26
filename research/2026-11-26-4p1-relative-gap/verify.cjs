'use strict';
const {readFileSync} = require('node:fs');
const {join} = require('node:path');
const {gunzipSync} = require('node:zlib');
const {createHash} = require('node:crypto');
const assert = require('node:assert/strict');
const file = gunzipSync(Buffer.from(readFileSync(join(__dirname,'seeds.txt.gz.b64'),'utf8'),'base64'));
const sha256 = createHash('sha256').update(file).digest('hex');
const [P,N] = file.toString('ascii').trimEnd().split('\n\n').map(part => {
  const rows = part.split('\n').map(line => {
    assert.match(line,/^[+-] [123]+ [123]+$/);
    const [s,a,b] = line.split(' ');
    return [s === '+' ? 1 : -1,a,b];
  });
  assert.equal(rows.length,32296);
  assert(rows.every(([sign],i) => sign === (i < 16148 ? 1 : -1)));
  return rows;
});
const mul=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const adj=([a,b,c,d])=>[d,-b,-c,a];
const matrix=w=>[...w].reduce((M,k)=>mul(M,[0n,1n,1n,BigInt(k)]),[1n,0n,0n,1n]);
const R=[-10n,11n,0n,10n], F=[73n,-27n,100n,-37n];
const [A,B,U,V]=['12','21','12221','22112'].map(matrix);
assert.deepEqual(mul(A,mul(U,adj(A))),F);
assert.deepEqual(mul(R,mul(B,mul(V,mul(adj(B),adj(R))))),F.map(x=>-100n*x));
const verify = (function verify(P,N){
 const S=10n**34n;
 const sqrt=n=>{let lo=0n,hi=n+1n;while(hi-lo>1n){const m=(lo+hi)>>1n;if(m*m<=n)lo=m;else hi=m;}return lo;};
 const [s2,s13]=[2n,13n].map(n=>sqrt(n*S*S));
 const loT=s2-S, hiT=loT+1n, alphaL=(11n*S+s13)/20n,alphaU=alphaL+1n,betaL=(11n*S-s13-1n)/20n,betaU=betaL+1n;
 const offset=11n*S/10n;
 const cf=(w,lo=loT,hi=hiT)=>{
  let a=1n,b=0n,c=0n,d=1n;
  for(const ch of w){const k=BigInt(ch);[a,b,c,d]=[b,a+k*b,d,c+k*d];}
  const x=S*(a*lo+b*S)/(c*lo+d*S),y=S*(a*hi+b*S)/(c*hi+d*S);
  return x<=y?[x,y+1n]:[y,x+1n];
 };
 const max=(x,y)=>x>y?x:y;
 const banned=w=>["131","132","231"].some(s=>(w+"22").includes(s));
 const abs=x=>x<0n?-x:x;
 const base=1_000_000n;
 // Check |h|<1/8 on the full physical seed rectangle.
 const e=cf("12",5n*S/19n,19n*S/24n+1n), [lo,hi]=cf("21",5n*S/19n,19n*S/24n+1n);
 const ends=e.concat([offset-hi,offset-lo]);
 if(ends.some(x=>8n*max(abs(x-alphaL),abs(x-alphaU))>=x-betaU))throw Error("h");
 // Check 0.000770 < |lambda| < 0.000771.
 const [p,q]=[alphaL,alphaU].map(x=>100n*x-37n*S);
 if(!(770n*q*q<base*S*S && 771n*p*p>base*S*S))throw Error("lambda");
 function measure(arr, norm){
   let report=[],prev=null,signBefore=0,wo=0n;
   for(const row of arr){
    if(!Array.isArray(row))throw Error("missing");
    const [sign0,a,b]=row,sign=Math.sign(sign0);
    if(!/^12[12]/.test(a)||!/^21[12]/.test(b)||banned(a)||banned(b))throw Error("grammar");
    const [x,X]=cf(a),[y,Y]=cf(b),z=offset-Y,Z=offset-y;
    let lower=x+y-offset, upper=X+Y-offset;
    if(sign<0)[lower,upper]=[-upper,-lower];
    if(lower<=0n)throw Error("sign");
    if(norm){
      const denLo=(x-betaU)*(z-betaU),denHi=(X-betaL)*(Z-betaL);
      if(x<betaU||z<betaU)throw Error("branch");
      lower=13n*S*S*lower/(100n*denHi);
      upper=13n*S*S*upper/(100n*denLo)+1n;
    }
    const cur=[lower,upper];
    if(sign!==signBefore){
      if(prev)report.at(-1).last=prev;
      report.push({sign,first:cur});
      prev=null;signBefore=sign;
    }
    if(prev){
      if(cur[0]<=prev[1])throw Error("mesh not strictly sorted");
      wo=max(wo,(base*cur[1]+prev[0]-1n)/prev[0]);
    }
    prev=cur;
   }
   report.at(-1).last=prev;
   return {report:report.map(e=>[e.sign,...e.first.map(String),...e.last.map(String)]),worst:String(wo)};
 }
 const pMesh=measure(P,false),nMesh=measure(N,true);
 const cap=9_990n*S/1_000_000_000n;
 const min=(a,b)=>a<b?a:b;
 const physicalStart=pMesh.report.map(e=>BigInt(e[2])).reduce(max);
 const physicalEnd=pMesh.report.map(e=>BigInt(e[3])).reduce(min);
 const normalizedStart=nMesh.report.map(e=>BigInt(e[2])).reduce(max);
 const normalizedEnd=nMesh.report.map(e=>BigInt(e[3])).reduce(min);
 const plus=base+97n,minus=base-97n;
 if(BigInt(pMesh.worst)>=1_001_000n||BigInt(nMesh.worst)*plus**2n>=1_001_000n*minus**2n)throw Error("ratio");
 if(!(physicalEnd>cap && 771n*base*normalizedStart<physicalEnd*minus**2n && 770n*base*normalizedEnd>physicalStart*plus**2n && 770n*normalizedEnd*minus**2n>base*normalizedStart*plus**2n))throw Error("scale overlap");
 return {P:pMesh,N:nMesh,certifiedRatio:"1/1000",certifiedRadius:"0.00000999"};
});
const verifyByFolding = (function verify(P,N){
 const S=10n**34n;
 const sqrt=n=>{let lo=0n,hi=n+1n;while(hi-lo>1n){const m=(lo+hi)>>1n;if(m*m<=n)lo=m;else hi=m;}return lo;};
 const [s2,s13]=[2n,13n].map(n=>sqrt(n*S*S));
 const loT=s2-S, hiT=loT+1n, alphaL=(11n*S+s13)/20n,alphaU=alphaL+1n,betaL=(11n*S-s13-1n)/20n,betaU=betaL+1n;
 const offset=11n*S/10n;
 const cf=(w,lo=loT,hi=hiT)=>{
  for(const ch of [...w].reverse()){
   const k=BigInt(ch);
   [lo,hi]=[S*S/(k*S+hi),(S*S+k*S+lo-1n)/(k*S+lo)];
  }
  return [lo,hi];
 };
 const max=(x,y)=>x>y?x:y;
 const banned=w=>["131","132","231"].some(s=>(w+"22").includes(s));
 const abs=x=>x<0n?-x:x;
 const base=1_000_000n;
 // Check |h|<1/8 on the full physical seed rectangle.
 const e=cf("12",5n*S/19n,19n*S/24n+1n), [lo,hi]=cf("21",5n*S/19n,19n*S/24n+1n);
 const ends=e.concat([offset-hi,offset-lo]);
 if(ends.some(x=>8n*max(abs(x-alphaL),abs(x-alphaU))>=x-betaU))throw Error("h");
 // Check 0.000770 < |lambda| < 0.000771.
 const [p,q]=[alphaL,alphaU].map(x=>100n*x-37n*S);
 if(!(770n*q*q<base*S*S && 771n*p*p>base*S*S))throw Error("lambda");
 function measure(arr, norm){
   let report=[],prev=null,signBefore=0,wo=0n;
   for(const row of arr){
    if(!Array.isArray(row))throw Error("missing");
    const [sign0,a,b]=row,sign=Math.sign(sign0);
    if(!/^12[12]/.test(a)||!/^21[12]/.test(b)||banned(a)||banned(b))throw Error("grammar");
    const [x,X]=cf(a),[y,Y]=cf(b),z=offset-Y,Z=offset-y;
    let lower=x+y-offset, upper=X+Y-offset;
    if(sign<0)[lower,upper]=[-upper,-lower];
    if(lower<=0n)throw Error("sign");
    if(norm){
      const denLo=(x-betaU)*(z-betaU),denHi=(X-betaL)*(Z-betaL);
      if(x<betaU||z<betaU)throw Error("branch");
      lower=13n*S*S*lower/(100n*denHi);
      upper=13n*S*S*upper/(100n*denLo)+1n;
    }
    const cur=[lower,upper];
    if(sign!==signBefore){
      if(prev)report.at(-1).last=prev;
      report.push({sign,first:cur});
      prev=null;signBefore=sign;
    }
    if(prev){
      if(cur[0]<=prev[1])throw Error("mesh not strictly sorted");
      wo=max(wo,(base*cur[1]+prev[0]-1n)/prev[0]);
    }
    prev=cur;
   }
   report.at(-1).last=prev;
   return {report:report.map(e=>[e.sign,...e.first.map(String),...e.last.map(String)]),worst:String(wo)};
 }
 const pMesh=measure(P,false),nMesh=measure(N,true);
 const cap=9_990n*S/1_000_000_000n;
 const min=(a,b)=>a<b?a:b;
 const physicalStart=pMesh.report.map(e=>BigInt(e[2])).reduce(max);
 const physicalEnd=pMesh.report.map(e=>BigInt(e[3])).reduce(min);
 const normalizedStart=nMesh.report.map(e=>BigInt(e[2])).reduce(max);
 const normalizedEnd=nMesh.report.map(e=>BigInt(e[3])).reduce(min);
 const plus=base+97n,minus=base-97n;
 if(BigInt(pMesh.worst)>=1_001_000n||BigInt(nMesh.worst)*plus**2n>=1_001_000n*minus**2n)throw Error("ratio");
 if(!(physicalEnd>cap && 771n*base*normalizedStart<physicalEnd*minus**2n && 770n*base*normalizedEnd>physicalStart*plus**2n && 770n*normalizedEnd*minus**2n>base*normalizedStart*plus**2n))throw Error("scale overlap");
 return {P:pMesh,N:nMesh,certifiedRatio:"1/1000",certifiedRadius:"0.00000999"};
});
const audits=[verify(P,N),verifyByFolding(P,N)];
assert.deepEqual(audits.map(a=>[a.P.worst,a.N.worst]),Array(2).fill(['1000590','1000610']));
console.log(JSON.stringify({sha256,rows:P.length+N.length,audits},null,2));
