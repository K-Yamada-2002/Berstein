// Independent forward-matrix proof audit for the two-arm splices.
const data=[{"arms":[["11212","21"],["2121","111333"]],"floor":"3.9452945547596900000","ties":[],"cut":[60,65]},{"arms":[["1121211","23"],["21211","331113"]],"floor":"3.9453078935569299000","ties":[],"cut":[60,64]},{"arms":[["112232","111333"],["212123112232","111333"]],"floor":"3.9515484198103500000","ties":[6],"cut":[65,65]},{"arms":[["1122321231121","111333"],["2121231132112","23"]],"floor":"3.9515507574325599000","ties":[],"cut":[65,60]},{"arms":[["11211212","23"],["2111","111333"]],"floor":"3.9633564932331600000","ties":[],"cut":[60,65]},{"arms":[["1121121211321","111333"],["2111111","331113"]],"floor":"3.9633614313171799000","ties":[],"cut":[65,64]},{"arms":[["1231","12"],["31112113211321112311231121","111333"]],"floor":"3.9703882707173700000","ties":[],"cut":[60,65]},{"arms":[["12311231121","111333"],["31112","23"]],"floor":"3.9704043902924299000","ties":[],"cut":[65,60]},{"arms":[["13322","213331"],["322","213331"]],"floor":"4.0600936249576300000","ties":[-2],"cut":[64,64]},{"arms":[["1332311111323112311132211132","213331"],["322331332311111323112311132211132","213331"]],"floor":"4.0601173768734599000","ties":[5],"cut":[64,64]},{"arms":[["123311231111","3313"],["21111332233","113231"]],"floor":"4.0805308119317079120","ties":[],"cut":[62,64]},{"arms":[["123311231","111323"],["2111133223","323111"]],"floor":"4.0805308121887804125","ties":[],"cut":[64,65]},{"arms":[["123312212312","231113"],["21111321","3313"]],"floor":"4.0806296333220346503","ties":[],"cut":[64,62]},{"arms":[["1233122","111323"],["21111321321","111323"]],"floor":"4.0806297459497536736","ties":[],"cut":[64,64]},{"arms":[["123312211132","3313"],["21111321321111","3313"]],"floor":"4.0806297464264099991","ties":[],"cut":[62,62]},{"arms":[["1233122","111323"],["211113213211112","1333"]],"floor":"4.0806297466845418755","ties":[],"cut":[64,63]},{"arms":[["121133133","3133"],["213212133","3133"]],"floor":"4.0804929686013400000","ties":[],"cut":[62,62]},{"arms":[["1211331132","311132"],["2132133133","3133"]],"floor":"4.0804999623589800000","ties":[],"cut":[64,62]}];
const rev=s=>[...s].reverse().join("");
const cmp=([a,b],[c,d])=>a*d-b*c;
function fr(w){
 let a=1n,b=0n,c=0n,d=1n;
 for(const x of w){let e=BigInt(x);[a,b,c,d]=[b,a+e*b,d,c+e*d]}
 let p=[a+4n*b,c+4n*d],q=[4n*a+5n*b,4n*c+5n*d];
 return cmp(p,q)>0n?[q,p]:[p,q]
}
function ht(w,k){
 let l=fr(rev(w.slice(0,k))),r=fr(w.slice(k+1));
 return l.map(([a,b],i)=>{let[c,d]=r[i];return [3n*b*d+a*d+b*c,b*d]})
}
const e=([p,q],n)=>p+q.repeat(n).slice(0,n);
const rad=33;let bulk=0,sp=0;
for(const q of data){
 let F=[BigInt(q.floor.replace(".","")),10n**19n];
 let L=e(q.arms[0],140),R=e(q.arms[1],140),full=rev(L)+"3"+R,c=L.length;
 if(cmp(ht(full,c)[0],F)<=0n||cmp([35n,9n],F)>=0n)throw Error("marked or free-tail bound");
 for(const k of q.ties){
  const [a,b]=q.arms;
  if(a[1].length!==b[1].length||full[c+k]!=="3")throw Error("tie data");
  const n=Math.max(a[0].length,b[0].length)+Math.abs(k)+a[1].length;
  for(let i=-n;i<=n;i++)if(full[c+i]!==full[c+k-i])throw Error("tie reflection");
 }
 for(let i=rad;i<full.length-rad;i++)if(full[i]==="3"&&i!==c&&!q.ties.includes(i-c)){
  if(cmp(ht(full.slice(i-rad,i+rad+1),rad)[1],F)>=0n)throw Error("core/period bound "+i);bulk++;
 }
 for(const [side,[p,t]] of q.arms.entries()){
  const n=q.cut[side]+24;
  if(24%t.length!==0||n<2*rad+t.length)throw Error("splice phase or run length");
  const f=e(["",t],n)+"22";
  for(let j=n-rad;j<n;j++)if(f[j]==="3"){
   const w=f.slice(j-rad);
   if(cmp(ht(w,rad)[1],F)>=0n)throw Error("splice-window bound "+j);sp++;
  }
 }
}
if(bulk!==1962||sp!==588)throw Error("census");
console.log({bulk,sp});
