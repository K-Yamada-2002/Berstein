// Exact concrete t30 bracket for short313 cap-four; closure and mask adoption separate.
const l="1221",r="1332",B=[[1n,4n],[4n,5n]],bad="313";
const cmp=([a,b],[c,d])=>a*d<c*b?-1:a*d===c*b?0:1;
const mul=([a,b],[c,d])=>[a*c,b*d],add=([a,b],[c,d])=>[a*d+b*c,b*d];
const mob=(w,t)=>[...w].reverse().reduce(([a,b],d)=>[b,a+BigInt(d)*b],t);
const extrema=(w,lo)=>{
 let state=w.slice(-2),u="";
 for(let i=0;i<65;i++){
   const choices=[..."123"].filter(d=>!(state+d).endsWith(bad));
   if(!choices.includes("2"))throw Error("2 must extend every state");
   const d=lo===((i+w.length)%2===0)?choices.at(-1):choices[0];
   state=(state+d).slice(-2);u+=d;
 }
 return B.map(t=>mob(w+u,t)).sort(cmp);
};
const sum=(a,b)=>add([3n,1n],add(a,b));
const L=extrema(l,true),R=extrema(r,true),H=extrema(l,false),K=extrema(r,false);
const knot=(t,up)=>add(mul([32n-t,32n],sum(L[up],R[up])),mul([t,32n],sum(H[up],K[up])));
const check=(x,sign)=>{const [a,b]=x;if(a<=0n||BigInt(sign)*(a*a-20n*b*b)<=0n)throw Error("sqrt20 boundary");};
check(knot(29n,1),-1);
check(knot(31n,0),1);
if(cmp(knot(31n,0),[447213595499959n,10n**14n])<=0)throw Error("no previous overlap");
const w=[...l].reverse().join("")+"3"+r;
const caps=[];
for(let i=0;i<w.length-2;i++)if(w.slice(i,i+3)===bad)for(const j of [i,i+2])if(j!==l.length){
 const A=[...w.slice(0,j)].reverse().join(""),D=w.slice(j+1);
 const c=sum(B.map(t=>mob(A,t)).sort(cmp)[1],B.map(t=>mob(D,t)).sort(cmp)[1]);check(c,-1);caps.push(c.map(String));
}
if(caps.length!==1)throw Error("unexpected frozen exceptional site");
const mat=w=>[...w].reduce(([a,b,c,d],x)=>[b,a+BigInt(x)*b,d,c+BigInt(x)*d],[1n,0n,0n,1n]);
let state="31",word="1";
for(let k=1;k<=12;k++){
 const ds=[..."123"].filter(x=>!(state+x).endsWith(bad));
 const d=k%2?ds.at(-1):ds[0];word+=d;state=(state+d).slice(-2);
}
if(word!=="1213".repeat(3)+"1"||state!=="31")throw Error("maximal legal tail orbit");
const [a,b,c,d]=mat("1213");
if(3n*c+a-d!==0n||(a-d)**2n+4n*b*c!==20n*c*c||"3121".repeat(5).includes(bad))throw Error("bulk discriminant");
const legalDigit3Bound=add([3n,1n],add([4n,5n],[4n,9n]));check(legalDigit3Bound,-1);
console.log({exactBulkCap:"sqrt(20)",t30StraddlesExactSqrt20:true,strictOverlapAt447213595499959:true,offCenterExceptionCaps:caps});
