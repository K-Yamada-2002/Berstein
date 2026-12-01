import fs from 'node:fs';
import assert from 'node:assert/strict';
const q=s=>{const[a,b='1']=s.split('/');return [BigInt(a),BigInt(b)]};
const cmp=([a,b],[c,d])=>a*d-c*b;
const add=([a,b],[c,d])=>[a*d+c*b,b*d];
const height=(L,R)=>add([3n,1n],add(L,R));
const J=[[1n,4n],[4n,5n]];
function frame(w){
    const x=J.map(([p,u])=>{
        for(let k=w.length-1;k>=0;k--)[p,u]=[u,BigInt(w[k])*u+p];
        return [p,u];
    });
    return cmp(x[0],x[1])<=0n?x:x.reverse();
}
for(const line of fs.readFileSync(process.argv[2],'utf8').trim().split('\n')){
   const row=JSON.parse(line),[p,r]=row.prefixes,[a,b]=row.interval.map(q);
   const pad=row.pad;assert(pad.length>=52&&/^2+$/.test(pad));
   const [x,y]=frame(p+pad),[u,v]=frame(r+pad);
   const L=height(x,u),H=height(y,v);
   assert(cmp(a,L)<=0n && cmp(H,b)<=0n);
   assert(cmp(height([4n,5n],[4n,5n]),[46n,10n])===0n);
   assert(cmp([36n,10n],L)<0n); // for a site with digit at most 2
   const index=k=>k===0?'3':k<0?(p[-k-1]??'2'):(r[k-1]??'2');
   let n=0;
   for(let k=-p.length;k<=r.length;k++){
      if(!k||index(k)!=='3')continue;
      let w='',z='';
      for(let d=1;d<=25;d++){w+=index(k-d);z+=index(k+d);}
      assert(cmp(height(frame(w)[1],frame(z)[1]),L)<0n);
      n++;
   }
   console.log(JSON.stringify({accepted:true,interval:row.interval,individual_rivals:n,bounds:"independent [1/4,4/5], centered at both padded tails"}));
}
