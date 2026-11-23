// Independently verify L and M membership of the six reported endpoints.
// Usage: node check-endpoint-membership.cjs
const cases=[[[["123311231111","3313"],["21111332233","113231"]],""],[[["123311231","111323"],["2111133223","323111"]],"12"],[[["123312212312","231113"],["21111321","3313"]],""],[[["1233122","111323"],["21111321321","111323"]],""],[[["123312211132","3313"],["21111321321111","3313"]],""],[[["1233122","111323"],["211113213211112","1333"]],""]];
const mm=w=>{let a=1n,b=0n,c=0n,d=1n;for(const x of w)[a,b,c,d]=[b,a+BigInt(x)*b,d,c+BigInt(x)*d];return [a,b,c,d];};
const cmp=(a,b)=>a[0]*b[1]-a[1]*b[0];
function end(w,max){const [a,b,c,d]=mm(w);return max===(w.length%2===0)?[a+b,c+d]:[b,d];}
function sum(x,y){return [3n*x[1]*y[1]+x[0]*y[1]+x[1]*y[0],x[1]*y[1]];}
const rev=w=>[...w].reverse().join("");
const make=([p,q],n)=>p+q.repeat(Math.ceil(n/q.length)).slice(0,n);
function check(condition,message){if(!condition)throw Error(message);}
const expected=[75,46,71,44,96,70];
for(const [i,[arms,bridge]] of cases.entries()){
 const lower=sum(...arms.map(a=>end(make(a,120),false)));
 check(cmp(lower,[18n,5n])>0n,"digit-1/2 cap");
 let first;
 for(let n of [82,94,106,118]){
  const [l,r]=arms.map(a=>make(a,n)),w=rev(l)+"3"+r+bridge,rad=29,S=new Set();
  for(let j=0;j<w.length;j++){
   if(j===l.length||w[j]!=="3")continue;
   let z="";for(let k=-rad;k<=rad;k++)z+=w[(j+k+w.length)%w.length];
   S.add(z);
   const upper=sum(end(rev(z.slice(0,rad)),true),end(z.slice(rad+1),true));
   check(cmp(upper,lower)<0n,"noncentral phase "+i+" "+n+" "+z);
  }
  check(S.size===expected[i],"phase count");
  const key=[...S].sort().join("|");
  if(first===undefined)first=key;else check(first===key,"changed phase set");
 }
 console.log({endpoint:i+1,noncentral3Windows:expected[i],passed:true});
}
// Proof beyond tested levels: start each periodic section with 82 digits;
// increments of 12 preserve the two terminal phases. Radius-29 windows
// cannot meet both ends of a periodic section. Windows near any junction
// therefore stay the same (including the fixed seam bridge); each isolated
// pure-period phase already occurs among the 82-58 interior centers.
// Designated marked center tends to the stated value; all other 3 heights
// are bounded strictly below it by the phase checks, and 1/2 heights <=3.6.
