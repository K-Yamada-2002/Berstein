import assert from 'node:assert/strict';
const add=([a,b],[c,d])=>[a*d+b*c,b*d],cmp=([a,b],[c,d])=>a*d<b*c?-1:a*d>b*c?1:0;
const bracket=w=>{
  const z=w.repeat(Math.ceil(140/w.length)).slice(0,140);
  return [[1n,4n],[4n,5n]].map(t=>[...z].reduceRight(([p,q],a)=>[q,p+BigInt(a)*q],t)).sort(cmp);
};
const transpose=w=>[...w].reverse().join('');
const sqcmp=([a,b],N,C)=>a*a*C*C-N*b*b;
let TT=[29n,520n],CC=[7n,117n],earlier=null;
for(let n=1;n<=17;n++){
  const w='3121'.repeat(n)+'3221',L=w.length;
  while(TT.length<=n){
    let k=TT.length; TT.push(18n*TT[k-1]-TT[k-2]);
    CC.push(18n*CC[k-1]-CC[k-2]-(k%2===0?12n:8n));
  }
  let brackets=[];
  for(let i=0;i<L;i++){
    const fr=w.slice(i+1)+w.slice(0,i+1);
    const bk=transpose(w.slice(i)+w.slice(0,i));
    const P=bracket(fr), Q=bracket(bk);
    brackets.push([add([BigInt(w[i]),1n],add(P[0],Q[0])),add([BigInt(w[i]),1n],add(P[1],Q[1]))]);
  }
  const N=TT[n]*TT[n]-4n,C=CC[n];
  const marked=4*(n-Math.ceil(n/2)),H=brackets[marked];
  assert(sqcmp(H[0],N,C)<0n&&sqcmp(H[1],N,C)>0n);
  assert(sqcmp(H[1],20n,1n)<0n);
  for(let i=0;i<L;i++)if(i!==marked)assert(cmp(brackets[i][1],H[0])<0);
  if(earlier)assert(cmp(earlier,H[0])<0);
  earlier=H[1];
}
console.log('Independent raw continued-fraction folds: 17 exact recurrence/phase brackets pass.');
