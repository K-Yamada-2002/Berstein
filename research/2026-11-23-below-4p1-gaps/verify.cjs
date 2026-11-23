// Exact rational replay. No search decisions depend on floating point.
const unit = 10n ** 14n;
const intervals = [
  ["3.94529455478969", "3.94530789355693", 22],
  ["3.95154841984035", "3.95155075743256", 22],
  ["3.96335649326316", "3.96336143131718", 22],
  ["3.97038827074737", "3.97040439029243", 22],
  ["4.06009362498763", "4.06011737687346", 22],
  ["4.08049296860160", "4.08049996235845", 22],
  ["4.08053081193175", "4.08053081218874", 22],
  ["4.08062963332209", "4.08062974594968", 22],
  ["4.08062974642648", "4.08062974668443", 22],
];
const digits = "123";
const reverse = w => [...w].reverse().join("");
function value(word, numerator, denominator) {
  for (let i = word.length - 1; i >= 0; i--) {
    [numerator, denominator] = [denominator, BigInt(word[i]) * denominator + numerator];
  }
  return [numerator, denominator];
}
function compare([a,b],[c,d]) {
  const v = a*d - b*c;
  return v < 0n ? -1 : v > 0n ? 1 : 0;
}
function tail(word) {
  const ends = [value(word,1n,4n), value(word,4n,5n)];
  return word.length % 2 ? ends.reverse() : ends;
}
function height([a,b],[c,d]) {
  return [3n*b*d + a*d + c*b, b*d];
}
function central(word,i) {
  const left = tail(reverse(word.slice(0,i)));
  const right = tail(word.slice(i+1));
  return [height(left[0],right[0]), height(left[1],right[1])];
}
const decimal = x => [BigInt(x.replace(".","")),unit];
function exclude([a,b,limit]) {
  const lower = decimal(a), upper = decimal(b);
  if (compare(lower,[18n,5n])<=0 || compare(upper,[22n,5n])>=0) {
    throw Error("target outside independently justified alphabet and centre range");
  }
  let words = ["3"];
  const counts = [];
  for (let n = 1; n <= limit && words.length; n++) {
    const next = [];
    for (const w of words) for (const l of digits) for (const r of digits) {
      const q = l+w+r;
      const [lo,hi] = central(q,n);
      if (compare(hi,lower)<0 || compare(lo,upper)>0) continue;
      const ceiling = compare(hi,upper)<0 ? hi : upper;
      let valid = true;
      for (let i = 0; i < q.length; i++) {
        if (i !== n && q[i] === "3" && compare(central(q,i)[0],ceiling)>0) {
          valid = false;
          break;
        }
      }
      if (valid) next.push(q);
    }
    words = next;
    counts.push(words.length);
  }
  if (words.length) throw Error("unresolved "+a+" "+b);
  return {lo:a,hi:b,counts};
}
const left = "1233122111323111", right = "2111132132111132";
const pad = "1".repeat(45), word = pad+reverse(left)+"3"+right+pad;
const mid = pad.length+left.length, [heightLo,heightHi] = central(word,mid);
const lower = decimal("4.08062974601945"), upper = decimal("4.08062974601947");
if (compare(heightLo,lower)<=0 || compare(heightHi,upper)>=0) throw Error("witness interval");
if (compare(decimal(intervals[7][1]),lower)>=0 || compare(upper,decimal(intervals[8][0]))>=0) {
  throw Error("witness must separate the two exclusions");
}
let maxOther = [18n,5n];
for (let i=0;i<word.length;i++) if (i!==mid && word[i]==="3") {
  const [,v]=central(word,i);
  if (compare(maxOther,v)<0) maxOther=v;
}
if (compare(maxOther,lower)>=0) throw Error("noncentral witness bound");
const controls = [
  ["1113311213213213211","4.08051136239518","4.08051136239521",5,6],
  ["2311213213211221331","4.08057606856241","4.08057606856244",6,7],
];
for (const [core,a,b,lowerGap,upperGap] of controls) {
  const w = pad+core+pad;
  let maxLo = [18n,5n], maxHi = [18n,5n];
  for (let i=0;i<w.length;i++) if (w[i]==="3") {
    const [x,y] = central(w,i);
    if (compare(x,maxLo)>0) maxLo=x;
    if (compare(y,maxHi)>0) maxHi=y;
  }
  if (compare(maxLo,decimal(a))<=0 || compare(maxHi,decimal(b))>=0) throw Error("control range "+core);
  if (compare(decimal(intervals[lowerGap][1]),decimal(a))>=0 || compare(decimal(b),decimal(intervals[upperGap][0]))>=0) throw Error("controls must separate exclusions");
}
const report=intervals.map(exclude);
console.log(JSON.stringify({report,witness:{left,right,lower:"4.08062974601945",upper:"4.08062974601947",otherUpperGrid:String((maxOther[0]*unit+maxOther[1]-1n)/maxOther[1])},controls},null,2));
