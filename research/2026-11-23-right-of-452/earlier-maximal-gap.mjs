// Exact verifier for the maximal gap containing 4.52079422593.
// Run with node. All decisions use BigInt rational arithmetic.
const alphabet = "1234";
const reverse = (word) => [...word].reverse().join("");
const compare = ([a,b],[c,d]) => a*d-b*c;
const plus = ([a,b],[c,d]) => [a*d+c*b,b*d];
const digits = 10n**14n;
const lower = [452079422589195n,digits];
const upper = [452079422597049n,digits];
const tails = new Map([["",[[1n,5n],[5n,6n]]]]);

function tailBounds(word) {
  if (tails.has(word)) return tails.get(word);
  const [[a,b],[c,d]] = tailBounds(word.slice(1));
  const k = BigInt(word[0]);
  const bounds = [[d,c+k*d],[b,a+k*b]];
  tails.set(word,bounds);
  return bounds;
}

function heights(word, index) {
  const left = tailBounds(reverse(word.slice(0,index)));
  const right = tailBounds(word.slice(index+1));
  return [0,1].map(k=>plus([BigInt(word[index]),1n],plus(left[k],right[k])));
}

function assert(condition, message) {
  if (!condition) throw Error(message);
}

// For m<5 all digits are <=4; an attained center at m>4 is 3 or 4.
// Reflection is broken by comparing the two prefixes from the center outward.
let roots = [["3","",""],["4","",""]];
const counts = [];
for (let radius=1; radius<=19; radius++) {
  const next = [];
  for (const [center,left,right] of roots) {
    for (const a of alphabet) for (const b of alphabet) {
      if (left===right && a>b) continue;
      const x=left+a, y=right+b;
      const w=reverse(x)+center+y;
      const [lo,hi]=heights(w,radius);
      if (compare(lo,upper)>0n || compare(hi,lower)<0n) continue;
      const cap=compare(hi,upper)<0n ? hi : upper;
      if ([...w].some((k,i)=>i!==radius && Number(k)>=3 && compare(heights(w,i)[0],cap)>0n)) continue;
      next.push([center,x,y]);
    }
  }
  roots=next;
  counts.push(roots.length);
}
const expected = [["3","1212133213121313111","1312123313121313111"],["3","1212133213134443111","1312123313123131213"],["3","1212133213134443112","1312123313123131213"],["3","1212133213134443113","1312123313123131213"],["3","1212133213134443121","1312123313123131213"],["3","1212133213134443122","1312123313123131213"],["3","1212133213134443123","1312123313123131213"],["3","1212133213134443131","1312123313123131213"],["3","1212133213134443132","1312123313123131213"],["3","1212133213134443133","1312123313123131213"],["3","1212133213134443134","1312123313123131213"]];
roots.sort((a,b)=>a.join().localeCompare(b.join()));
assert(JSON.stringify(roots)===JSON.stringify(expected),"Unexpected surviving centers");

// In a sequence with m<=upper no word below may occur. Verify each certificate.
const forbidden = [
  "14","24","41","42","343","23443","23444","31313","33443","33444",
  "34432","34433","34434","43443","43444","44432","44433","44434",
  "213131213","312131312","31212131312121","12121313121213",
  "21213131212131","13121213131212",
];
for (const w of forbidden) {
  assert([...w].some((k,i)=>Number(k)>=3 && compare(heights(w,i)[0],upper)>0n),
         "Unverified forbidden word "+w);
}
const prefixes = [...new Set(forbidden.flatMap(w=>Array.from(
  {length:w.length},(_,i)=>w.slice(0,i)
)))].sort((a,b)=>b.length-a.length);
const transitions = new Map(prefixes.map(state=>[state,[...alphabet].map(k=>{
  const w=state+k;
  return forbidden.some(f=>w.endsWith(f)) ? null : prefixes.find(p=>w.endsWith(p));
})]));
const live=new Set(prefixes);
for (let changed=true; changed;) {
  changed=false;
  for (const p of live) if (!transitions.get(p).some(q=>live.has(q))) {
    live.delete(p);
    changed=true;
  }
}

function extremalTail(initial, maximize) {
  let state="";
  for (const k of initial) state=transitions.get(state)[Number(k)-1];
  let parity=initial.length%2, out="";
  const seen=new Map();
  while (!seen.has(state+":"+parity)) {
    seen.set(state+":"+parity,out.length);
    const order=(parity===0)===maximize ? alphabet : reverse(alphabet);
    const k=[...order].find(d=>live.has(transitions.get(state)[Number(d)-1]));
    assert(k!==undefined,"No infinite continuation");
    out+=k;
    state=transitions.get(state)[Number(k)-1];
    parity^=1;
  }
  const start=seen.get(state+":"+parity);
  return [initial+out.slice(0,start),out.slice(start)];
}
const endpointTails = roots.map(([,x,y],i)=>[
  extremalTail(x,i===0),extremalTail(y,i===0),
]);
const endpointWinner = [[["1212133213121313111","313121313111"],["1312123313121313111","313121313111"]],[["1212133213134443113","131213131113"],["1312123313123131213","131113131213"]]];

// The finite sample includes every radius-16 window meeting a preperiod,
// plus a representative of every periodic phase outside the preperiods.
function certifyEndpoint([[lp,lc],[rp,rc]]) {
  const radius=16;
  const left=lp+lc.repeat(8),right=rp+rc.repeat(8);
  const w=reverse(left)+"3"+right;
  const center=left.length;
  const [lo,hi]=heights(w,center);
  assert(compare(lo,lower)>0n && compare(hi,upper)<0n,"Endpoint outside proof window");
  let cap=[0n,1n];
  for(let i=radius;i<w.length-radius;i++) {
    if(i===center) continue;
    const high=heights(w.slice(i-radius,i+radius+1),radius)[1];
    if(compare(high,cap)>0n) cap=high;
  }
  assert(compare(cap,lo)<0n,"Another position might exceed the marked height");
  const leftPhysical=reverse(lc);
  assert(lc.length===rc.length && (leftPhysical+leftPhysical).includes(rc),
         "Tail phases cannot be glued directly");
  return [lo,hi,cap];
}

function decimal([n,d], roundUp) {
  const scale=10n**24n;
  const value=(n*scale+(roundUp?d-1n:0n))/d;
  return (value/scale)+"."+(value%scale).toString().padStart(24,"0");
}
const checked=endpointTails.map(certifyEndpoint);
const winnerIndex=endpointTails.findIndex(t=>JSON.stringify(t)===JSON.stringify(endpointWinner[1]));
assert(winnerIndex>0, "Expected right endpoint not found");
assert(JSON.stringify(endpointTails[0])===JSON.stringify(endpointWinner[0]), "Unexpected left extremum");
for (let i=1;i<checked.length;i++) {
  if (i!==winnerIndex) {
    assert(compare(checked[winnerIndex][1],checked[i][0])<0n,"Right extrema order ambiguous");
  }
}
assert(compare(checked[0][1],checked[winnerIndex][0])<0n,"Endpoint order ambiguous");
assert(compare(checked[0][1],[45207942258920013776970n,10n**22n])<0n,"Component endpoint bracket upper bound");
console.log("Surviving roots per depth",counts.join(","));
for (const i of [0,winnerIndex]) {
  const [lo,hi,cap]=checked[i];
  console.log(i===0?"alpha":"beta",endpointTails[i],decimal(lo,false),decimal(hi,true),
              "off-center upper bound",decimal(cap,true));
}
