// Targeted exact exclusion immediately above the Berstein conjecture's right end.
// node right-of-452-outer.mjs
// By compact recentering a Markov value in these targets has an attained height.
// Digits are <= 4, all fractional tails lie in [1/5, 5/6], and the center is 3 or 4.
const digits = [1,2,3,4];
const c = ([a,b],[d,e]) => a*e-b*d;
const plus = ([a,b],[d,e]) => [a*e+b*d,b*e];
function span(w) {
  const t = [[1n,5n],[5n,6n]].map(x => w.reduceRight(([a,b],d)=>[b,a+BigInt(d)*b],x));
  return c(...t)<=0n ? t : t.reverse();
}
function h(w,i) {
  const [a,b]=span(w.slice(0,i).reverse()),[d,e]=span(w.slice(i+1));
  const z=[BigInt(w[i]),1n];
  return [plus(z,plus(a,d)),plus(z,plus(b,e))];
}
for(const [A,B] of [[4520794248n,4520794252n],[4520796600n,4520797500n]]) {
  const lo=[A,1000000000n],hi=[B,1000000000n];
  let words=[[3],[4]], counts=[];
  for(let j=1;j<=10 && words.length;j++) {
    const next=[];
    for(const w of words) for(const x of digits) for(const y of digits) {
      const q=[x,...w,y];
      if(q.slice(0,j).reverse().join("")>q.slice(j+1).join(""))continue;
      const [a,b]=h(q,j);
      if(c(a,hi)>0n || c(b,lo)<0n)continue;
      const cap=c(b,hi)<0n ? b : hi;
      if(q.some((d,i)=>d>=3 && i!==j && c(h(q,i)[0],cap)>0n))continue;
      next.push(q);
    }
    words=next;
    counts.push(words.length);
  }
  if(words.length) throw new Error("Surviving candidates");
  console.log(A.toString(),B.toString(),counts.join(","));
}
