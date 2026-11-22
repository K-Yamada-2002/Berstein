const left='3111',right='3121';
const report=(() => {
const F=["31313","13131","31213"], A=["1","2","3"], good=s=>F.every(f=>!s.includes(f)), reverse=s=>[...s].reverse().join("");
const cf=(w,t)=>{let [n,d]=t;for(let i=w.length-1;i>=0;i--)[n,d]=[d,BigInt(w[i])*d+n];return [n,d];};
const cmp=(a,b)=>a[0]*b[1]-b[0]*a[1], sum=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]];
const Q=(n,d=1)=>[BigInt(n),BigInt(d)], top=(a,b)=>cmp(a,b)>=0n?a:b, cache=new Map;
function outward(history,wantMin){history=history.slice(-4);const key=history+"|"+wantMin;if(cache.has(key))return cache.get(key);
 let w="";for(let i=0;i<40;i++){const digits=A.filter(d=>good(history+d));if(!digits.includes("2"))throw Error("dead end");const next=(wantMin===(i%2===0))?digits.at(-1):digits[0];w+=next;history=(history+next).slice(-4);}
 const pair=[cf(w,Q(0)),cf(w,Q(1))].sort((a,b)=>cmp(a,b)>0n?1:-1);cache.set(key,pair);return pair;}
function upper(prefix,history){const p=prefix.length%2===1;return cf(prefix,outward(history,p)[p?0:1]);}
const backward=8, core=reverse(left)+"44"+right, center=4;
let best=Q(4), witness="digit 1/2", far=Q(4), farWitness="", farCount=0, nearCount=0;
const bump=(q,id)=>{if(cmp(q,best)>0n){best=q;witness=id;}};
let past=[""];for(let j=0;j<backward;j++)past=past.flatMap(s=>A.map(d=>s+d).filter(good));
for(const w of past){if(!good(w+"3"))continue;farCount++;const back=top(cf(reverse(w),Q(0)),cf(reverse(w),Q(1)));const b=sum(Q(3),sum(back,upper("",w+"3")));if(cmp(b,far)>0n){far=b;farWitness=w;}}
bump(far,"far "+farWitness);
for(let i=0;i<core.length;i++)if(i!==center&&i!==center+1)bump(sum(Q(core[i]),sum(upper(reverse(core.slice(0,i)),left),upper(core.slice(i+1),right))),"core "+(i-center));
for(const [side,near,other] of [["left",left,right],["right",right,left]]){
 let level=[""];for(let n=1;n<=backward;n++){let next=[];for(const ext of level)for(const d of A){const w=ext+d;if(!good(near+w))continue;next.push(w);nearCount++;if(d!=="3")continue;const bp=reverse(near+ext)+"44"+other;
 const q=sum(Q(3),sum(upper(bp,other),upper("",near+w)));bump(q,side+" "+w);}level=next;}}
const lower=(prefix,history)=>{const p=prefix.length%2===1;return cf(prefix,outward(history,!p)[p?1:0]);};
const strictDominance=cmp(lower(left,left),upper(right,right))>0n;if(!strictDominance)throw Error("dominance");
const t=10n**12n, f=r=>[(r[0]*t/r[1]).toString(),((r[0]*t+r[1]-1n)/r[1]).toString()];
return {strictDominance,farCount,nearCount,far:f(far),farWitness,max:f(best),witness,strictlyBelowCandidate:cmp(best,Q(450721500,100000000))<0n};
})();
if (!report.strictlyBelowCandidate) throw Error('noncentral bound');
console.log(JSON.stringify(report,null,2));
