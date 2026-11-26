'use strict';
const assert=(v,s)=>{if(!v)throw Error(s);};
const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a,rat=(a,b)=>{const g=gcd(a,b)*(b<0n?-1n:1n);return [a/g,b/g]};const plus=([a,b],[c,d])=>rat(a*d+b*c,b*d),cmp=([a,b],[c,d])=>a*d-b*c,rev=s=>[...s].reverse().join(''),rng=w=>[[5n,19n],[19n,24n]].map(t=>[...rev(w)].reduce(([a,b],k)=>rat(b,BigInt(k)*b+a),t)).sort((a,b)=>Number(cmp(a,b)));
const est=(u,v,j)=>plus([3n,1n],plus(rng(u)[j],rng(v)[j]));
const ub=est('122','211',1),crit=[['131',1,'177/43'],['2313',1,'22379/5427'],['122312',3,'67047/16306'],['32312',2,'36591/8866']];
assert(ub.join('/')==='33377/8140','upper');
for(const [w,j,k] of crit){const h=est(rev(w.slice(0,j)),w.slice(j+1),0);assert(w[j]==='3'&&h.join('/')===k&&cmp(h,ub)>0n,w);}
const banned=crit.flatMap(([w])=>[w,rev(w)]);
function greedy(a,b){let w=rev(b)+'3'+a,out='', seen=new Map();while(true){const st=w.slice(-5)+out.length%2;if(seen.has(st))return [out.slice(0,seen.get(st)),out.slice(seen.get(st))];seen.set(st,out.length);const d=[...(out.length%2?'123':'321')].find(k=>!banned.some(s=>(w+k).endsWith(s)));assert(d,'dead end');w+=d;out+=d;}}
const g=[greedy('122','211'),greedy('211','122')];const expand=([pre,cycle])=>(pre+cycle.repeat(6)).slice(0,36);
assert(expand(g[0])==='311132'.repeat(6)&&expand(g[1])==='323111'.repeat(6),'period');
const mm=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h], mat=w=>[...w].reduce((m,k)=>mm(m,[0n,1n,1n,BigInt(k)]),[1n,0n,0n,1n]);function pol(w,u){const A=mat(w),[e,f,g,h]=A,[a,b,c,d]=mm(mm(A,mat(u)),[h,-f,-g,e]),P=[c,d-a,-b],k=P.reduce(gcd,0n)*(c<0n?-1n:1n);return P.map(x=>x/k).join();}
assert(pol('122','311132')==='11,-36,20'&&pol('211','323111')==='20,-36,11','quadratic');
const windows=new Set();
for(let n=1;n<=3;n++)for(let k=1;k<=3;k++){const a='122'+'311132'.repeat(n),b='211'+'323111'.repeat(k), w='2222'+rev(a)+'3'+b+'2222';for(let j=2;j<w.length-2;j++)if(w[j]==='3'&&j!==4+a.length){const z=w.slice(j-2,j+3);windows.add(z<rev(z)?z:rev(z));}}
assert([...windows].sort().join()==='11322,11323','windows');
const capped=[...windows].map(w=>est(rev(w.slice(0,2)),w.slice(3),1).join('/'));
assert(capped.includes('56361/13802')&&capped.every(s=>cmp(s.split('/').map(BigInt),[56361n,13802n])<=0n),'guard');
console.log(JSON.stringify({upper:ub.join('/'),greedy:g,windows:[...windows].sort(),capped}));

function collar(hull) {
  const hh=(u,v,j)=>plus([3n,1n],plus(hull(u)[j],hull(v)[j]));
  const words=[...'123'].flatMap(a=>[...'123'].flatMap(b=>[...'123'].map(c=>a+b+c)));
  const target=[41n,10n];
  const lo=[11933n,2912n],hi=[612973n,149391n];
  let lower=null,upper=null,extra=0;
  const roots=[];
  for(const a of words)for(const b of words){
    let l=hh(a,b,0),h=hh(a,b,1);const w=rev(a)+'3'+b;
    if(!(a+b).includes('3')){
      if(cmp(l,hi)<0n&&cmp(h,lo)>0n) roots.push(a+'/'+b);
      continue;
    }
    for(let j=0;j<w.length;j++)if(j!==3&&w[j]==='3'){
      const bnd=hh(rev(w.slice(0,j)),w.slice(j+1),0);
      if(cmp(bnd,l)>0n)l=bnd;
    }
    if(cmp(l,h)>0n)continue;
    extra++;
    if(cmp(h,target)<0n) {if(!lower||cmp(h,lower)>0n)lower=h;}
    else if(cmp(l,target)>0n){if(!upper||cmp(l,upper)<0n)upper=l;}
    else throw Error('nonbinary root crosses q');
  }
  assert(lower.join('/')===lo.join('/')&&upper.join('/')===hi.join('/')&&extra===361,'collar');
  assert(roots.join()==='121/211,121/212,122/211,211/121,211/122,212/121','roots');
  return {lo:lo.join('/'),hi:hi.join('/'),roots,extra};
}
const matrixHull=w=>{const [a,b,c,d]=mat(w);return [[5n,19n],[19n,24n]].map(([x,y])=>rat(a*x+b*y,c*x+d*y)).sort((x,y)=>Number(cmp(x,y)));};
const C=collar(rng),D=collar(matrixHull);
assert(JSON.stringify(C)===JSON.stringify(D),'matrix/fold agreement');
for(const [w,j,k] of crit){
 const c=plus([3n,1n],plus(matrixHull(rev(w.slice(0,j)))[0],matrixHull(w.slice(j+1))[0]));
 assert(c.join('/')===k,w+' matrix');
}
for(const w of windows){
 const h=plus([3n,1n],plus(matrixHull(rev(w.slice(0,2)))[1],matrixHull(w.slice(3))[1]));
 assert(h.join('/')===est(rev(w.slice(0,2)),w.slice(3),1).join('/'),'matrix cap');
}
console.log(JSON.stringify(C));
