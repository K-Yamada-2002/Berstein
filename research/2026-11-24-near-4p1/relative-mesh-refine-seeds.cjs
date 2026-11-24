// Witness discovery only; final exact verifier, not the float search, certifies the result.
const fs=require("node:fs");
const {P,Q,U,V,leftGuard,rightGuard,legal,certifyBand,minus,plus}=require("./relative-mesh.cjs");
const depth=Number(process.argv[2]), threshold=Number(process.argv[3]);
if(!Number.isInteger(depth)||depth<0||depth>13||!(threshold>0)||!process.argv[4])
 throw Error("usage: node relative-mesh-refine-seeds.cjs depth<=13 tolerance output.json [seed.json]");
const log=r=>console.log(JSON.stringify(r));
const seed=process.argv[5]?JSON.parse(fs.readFileSync(process.argv[5],"utf8")):null;
const hfloat=(word,side)=>{
 let t=Math.SQRT2-1;
 for(let i=word.length-1;i>=0;i--)t=1/(+word[i]+t);
 if(side)t=1.1-t;
 const a=(1328-3*Math.sqrt(11))/1805,b=(1328+3*Math.sqrt(11))/1805;
 return (t-a)/(t-b);
};
const diff=(a,b)=>(-6*Math.sqrt(11)/1805)*(a-b);
function choices(side){
 const [prefix,block,guard]=side?[Q,V,rightGuard]:[P,U,leftGuard];
 const pool=[];
 function dfs(word,d){
  const t=word.slice(prefix.length);
  if(legal(word+"22222")&&legal(prefix+block+t+"22222")&&legal(prefix+block+block+t+"22222")) pool.push([hfloat(word,side),word]);
  if(d<depth)for(const e of "123")if(legal(word+e))dfs(word+e,d+1);
 }
 dfs(guard,0);
 pool.sort((a,b)=>a[0]-b[0]);
 return pool;
}
const L=choices(false),RR=choices(true);
log({depth,threshold,choices:[L.length,RR.length]});
function close(want,sign){
 let i=0,j=0,best=Infinity,ans=null,checks=0;
 while(i<L.length&&j<RR.length){
  const d=sign*diff(L[i][0],RR[j][0]), err=Math.abs(d-want);
  checks++;
  if(err<best){best=err;ans=[d,L[i][1],RR[j][1]];if(err<want*threshold/20)break;}
  if((d>want)===(sign>0))i++;else j++;
 }
 return [ans,checks];
}
function refine(rows,sign){
 const data=rows.map(([a,b])=>[sign*diff(hfloat(a,false),hfloat(b,true)),a,b]).sort((a,b)=>a[0]-b[0]);
 const kept=[data[0]];let misses=0,trials=0,checks=0,added=0;
 function bridge(p,q){
  if(q[0]/p[0] <= 1+threshold){kept.push(q);return;}
  const [a,c]=close(Math.sqrt(p[0]*q[0]),sign);trials++;checks+=c;
  // Guard against float noise and finite pool gaps.
  if(!a || a[0] <= p[0]*(1+threshold/20)|| a[0] >= q[0]/(1+threshold/20)){
   misses++;kept.push(q);return;
  }
  added++;
  bridge(p,a);bridge(a,q);
 }
 for(let i=1;i<data.length;i++)bridge(data[i-1],data[i]);
 const out=kept.map(x=>x.slice(1));
 const verified=certifyBand(out,sign);
 log({sign,misses,trials,checks,added,verified});
 return out;
}
const result=[refine(seed?.[0]??minus,-1),refine(seed?.[1]??plus,1)];
fs.writeFileSync(process.argv[4],JSON.stringify(result));
