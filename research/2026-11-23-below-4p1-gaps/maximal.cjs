// Exact rational replay. No search decisions depend on floating point.
const unit = 10n ** 19n;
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
const decimal = x => [BigInt(x.replace(".","").padEnd(20,"0")),unit];
function explore([a,b,limit,budget=2200]) {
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
      if (reverse(q.slice(0,n))>q.slice(n+1)) continue;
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
    if (words.length>=budget) break;
  }
  return {lo:a,hi:b,counts,words};
}
function deviation(q, fix, side, seekSmaller, memory=32, lookahead=2) {
 const a=side===0?q.best.A:q.best.B, p=a[1], w=a[0]+p.repeat(100);
 const other=side===0?q.rfix:q.lfix;
 const hi=decimal(q.hi);
 const result={tests:0,asked:0,bad:[]};
 function screen(s) {
  for(let i=0;i<s.length;i++)if(s[i]==="3"&&compare(central(s,i)[0],hi)>0)return true;
  return false;
 }
 function cut(s,k) {
   if(screen(s))return true;
   return k>0&&[...digits].every(d=>cut(s+d,k-1));
 }
 const last=a[0].length+memory+(p.length%2?2*p.length:p.length);
 for(let i=fix.length;i<last;i++)for(const d of digits){
   if(d===w[i])continue;
   const movesSmaller=i%2===0?d>w[i]:d<w[i];
   if(movesSmaller!==seekSmaller)continue;
   result.tests++;
   const f=i>=a[0].length+memory;
   const raw=f?w.slice(i-memory,i)+d:reverse(other)+"3"+w.slice(0,i)+d;
   if(screen(raw))continue;
   result.asked++;
   if(!cut(raw,lookahead))result.bad.push({i,d,far:f,w:w.slice(Math.max(0,i-12),i+4)});
 }
 return result;
}

const endpoints = [
  {
    "prefixes": [
      "12331123111133133",
      "21111332233113231"
    ],
    "arms": [
      [
        "123311231111",
        "3313"
      ],
      [
        "21111332233",
        "113231"
      ]
    ],
    "range": [
      "4.0805308119317079120",
      "4.0805308119317079621"
    ],
    "edge": "4.0805308119317079620",
    "bridge": ""
  },
  {
    "prefixes": [
      "12331123111132311",
      "21111332233231113"
    ],
    "arms": [
      [
        "123311231",
        "111323"
      ],
      [
        "2111133223",
        "323111"
      ]
    ],
    "range": [
      "4.0805308121887804125",
      "4.0805308121887804626"
    ],
    "edge": "4.0805308121887804126",
    "bridge": "12"
  },
  {
    "prefixes": [
      "12331221231223111",
      "21111321331333133"
    ],
    "arms": [
      [
        "123312212312",
        "231113"
      ],
      [
        "21111321",
        "3313"
      ]
    ],
    "range": [
      "4.0806296333220346503",
      "4.0806296333220347004"
    ],
    "edge": "4.0806296333220347003",
    "bridge": ""
  },
  {
    "prefixes": [
      "12331221113231113",
      "21111321321111323"
    ],
    "arms": [
      [
        "1233122",
        "111323"
      ],
      [
        "21111321321",
        "111323"
      ]
    ],
    "range": [
      "4.0806297459497536736",
      "4.0806297459497537237"
    ],
    "edge": "4.0806297459497536737",
    "bridge": ""
  },
  {
    "prefixes": [
      "123312211132331",
      "21111321321111331"
    ],
    "arms": [
      [
        "123312211132",
        "3313"
      ],
      [
        "21111321321111",
        "3313"
      ]
    ],
    "range": [
      "4.0806297464264099991",
      "4.0806297464264100492"
    ],
    "edge": "4.0806297464264100491",
    "bridge": ""
  },
  {
    "prefixes": [
      "1233122111323111",
      "21111321321111213"
    ],
    "arms": [
      [
        "1233122",
        "111323"
      ],
      [
        "211113213211112",
        "1333"
      ]
    ],
    "range": [
      "4.0806297466845418755",
      "4.0806297466845419256"
    ],
    "edge": "4.0806297466845418756",
    "bridge": ""
  }
];
function check(condition,message) {
 if(!condition) throw Error(message);
}
function expand([prefix,period],n) {
 return prefix+period.repeat(n).slice(0,n);
}
function periodicAudit(q,lower,rad=29) {
 const A=expand(q.arms[0],82),B=expand(q.arms[1],82),ring=reverse(A)+"3"+B+q.bridge;
 const w=ring.repeat(3), middle=ring.length+A.length, seen=new Set();
 for(let j=ring.length;j<2*ring.length;j++){
  if(j===middle||w[j]!=="3")continue;
  const v=w.slice(j-rad,j+rad+1);
  if(seen.has(v))continue;
  seen.add(v);
  check(compare(central(v,rad)[1],lower)<0,"periodic seam or bulk "+v);
 }
 return seen.size;
}
function locatedAt(q) {
 const A=expand(q.arms[0],105),B=expand(q.arms[1],105);
 check(A.startsWith(q.prefixes[0])&&B.startsWith(q.prefixes[1]),"witness root");
 return central(reverse(A)+"3"+B,A.length);
}
function decimalOut([a,b],upper) {
 const scale=10n**26n;
 const value=(a*scale+(upper?b-1n:0n))/b;
 const text=String(value);
 return text[0]+"."+text.slice(1);
}
const gaps=[];
for(let g=0;g<endpoints.length;g+=2) {
 const l=endpoints[g],r=endpoints[g+1], result=explore([l.edge,r.edge,30,10000]);
 check(!result.words.length,"interior bridge failed "+g);
 gaps.push({lo:l.edge,hi:r.edge,depth:result.counts.length,max:Math.max(...result.counts)});
}
const report=endpoints.map((q,i)=>{
 const right=Boolean(i%2), [lfix,rfix]=q.prefixes, [lo,hi]=q.range;
 const [low,high]=locatedAt(q), edge=decimal(q.edge);
 check(compare(decimal(lo),low)<0&&compare(high,decimal(hi))<0,"endpoint outside comparison slice");
 check(compare(decimal(lo),edge)<0&&compare(edge,decimal(hi))<0,"inward bridge outside comparison slice");
 check(right?compare(edge,low)<0:compare(high,edge)<0,"wrong side of inward bridge");
 const roots=explore([lo,hi,17,10000]);
 check(roots.counts.length===17&&roots.words.length>0,"no root census");
 check(roots.words.every(w=>reverse(w.slice(0,17)).startsWith(lfix)&&w.slice(18).startsWith(rfix)), "an alternative root survives");
 const adapted={lfix,rfix,hi,best:{A:q.arms[0],B:q.arms[1]}};
 const signed=[deviation(adapted,lfix,0,right),deviation(adapted,rfix,1,right)];
 check(signed.every(x=>!x.bad.length),"undecided first deviation");
 const phases=periodicAudit(q,low);
 return {side:right?"right":"left",arms:q.arms,band:[decimalOut(low,false),decimalOut(high,true)],bridging:q.bridge,roots:roots.words.length,deviations:signed.map(x=>[x.tests,x.asked]),phases};
});
console.log(JSON.stringify({gaps,report},null,2));
