import {writeFileSync} from 'node:fs';
const J=[[2637n,10000n],[7914n,10000n]], bound=BigInt(process.argv[2]??11);
const rev=w=>[...w].reverse().join('');
const V=(w,t)=>[...w].reduceRight(([a,b],d)=>[b,a+BigInt(d)*b], t);
const lc=w=>V(w,J[w.length%2]);
const add=([a,b],[c,d])=>[a*d+c*b,b*d];
function forbidden(w){
 for(let i=0;i<w.length;i++)if(w[i]==='3'){
  const [a,b]=add(lc(rev(w.slice(0,i))),lc(w.slice(i+1)));
  if(10n*a>11n*b)return true;
 }
 return false;
}
let bad=[],f=[''];
for(let k=1;k<=bound;k++){
 f=f.flatMap(w=>[...'123'].map(x=>w+x)).filter(w=>!bad.some(v=>w.includes(v)));
 const fresh=f.filter(forbidden);
 if(fresh.some(w=>!fresh.includes(rev(w))))throw Error('reversal symmetry');
 bad.push(...fresh);
 f=f.filter(w=>!fresh.includes(w));
 console.log(k,fresh.length,bad.length,f.length);
}
writeFileSync('necessary-'+String(bound)+'.json',JSON.stringify(bad));
