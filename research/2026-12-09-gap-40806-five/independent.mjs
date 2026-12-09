// Exact rational replay using balanced full-radius extension (no C++ mesh logic).
import {readFileSync} from "node:fs";
const digits="123";
function rational(s){
 const [u,v=""]=s.split(".");
 return [BigInt(u+v),10n**BigInt(v.length)];
}
const reverse=w=>[...w].reverse().join("");
function tail(word){
 let [a,b,c,d]=[1n,4n,4n,5n];
 for(let i=word.length-1;i>=0;--i){
  const k=BigInt(word[i]);
  [a,b,c,d]=[d,k*d+c,b,k*b+a];
 }
 return [[a,b],[c,d]];
}
function cmp([a,b],[c,d]){const x=a*d-b*c;return x<0?-1:x>0?1:0}
function height(w,i){
 const L=tail(reverse(w.slice(0,i))),R=tail(w.slice(i+1));
 return [0,1].map(j=>{
  const [a,b]=L[j],[c,d]=R[j];return [3n*b*d+a*d+b*c,b*d];
 });
}
function exclude(a,b,r,max=1000000){
 let W=["3"], counts=[], tried=0;
 const A=rational(a),B=rational(b);
 if(cmp(A,[18n,5n])<=0||cmp(B,[22n,5n])>=0||cmp(A,B)>0)throw Error("target range");
 for(let n=1;n<=r&&W.length;++n){
  const V=[];
  for(const w of W)for(const l of digits)for(const d of digits){
   if(++tried>max)return {excluded:false,capped:true,counts};
   const z=l+w+d;
   const [lo,hi]=height(z,n);
   if(cmp(lo,B)>0||cmp(hi,A)<0)continue;
   const ceil=cmp(B,hi)<0?B:hi;
   if([...z].every((s,i)=>s!=="3"||i===n||cmp(height(z,i)[0],ceil)<=0))V.push(z);
  }
  counts.push(V.length);W=V;
 }
 return {excluded:W.length===0,counts,tried};
}
for(const line of readFileSync(process.argv[2],"utf8").trim().split("\n")){
 const [name,a,b]=line.split(/\s+/);
 const z=exclude(a,b,34);
 console.log(JSON.stringify({name,a,b,...z}));
}
