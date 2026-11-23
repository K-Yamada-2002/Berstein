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
    "arms": [
      [
        "11212",
        "21"
      ],
      [
        "2121",
        "111333"
      ]
    ],
    "prefixes": [
      "11212212121212",
      "21211113331113"
    ],
    "range": [
      "3.9452945547596900000",
      "3.9452945547896901000"
    ],
    "edge": "3.94529455478969",
    "depth": 14,
    "bridge": "31",
    "ties": [],
    "coupled": false
  },
  {
    "arms": [
      [
        "1121211",
        "23"
      ],
      [
        "21211",
        "331113"
      ]
    ],
    "prefixes": [
      "11212112323232",
      "21211331113331"
    ],
    "range": [
      "3.9453078935569299000",
      "3.9453078935869300000"
    ],
    "edge": "3.94530789355693",
    "depth": 14,
    "bridge": "2",
    "ties": [],
    "coupled": false
  },
  {
    "arms": [
      [
        "112232",
        "111333"
      ],
      [
        "212123112232",
        "111333"
      ]
    ],
    "prefixes": [
      "11223211133311",
      "21212311223211"
    ],
    "range": [
      "3.9515484198103500000",
      "3.9515484198403501000"
    ],
    "edge": "3.95154841984035",
    "depth": 14,
    "bridge": "",
    "ties": [
      6
    ],
    "coupled": false
  },
  {
    "arms": [
      [
        "1122321231121",
        "111333"
      ],
      [
        "2121231132112",
        "23"
      ]
    ],
    "prefixes": [
      "11223212311211",
      "2121231132112"
    ],
    "range": [
      "3.9515507574325599000",
      "3.9515507574625600000"
    ],
    "edge": "3.95155075743256",
    "depth": 14,
    "bridge": "",
    "ties": [],
    "coupled": false
  },
  {
    "arms": [
      [
        "11211212",
        "23"
      ],
      [
        "2111",
        "111333"
      ]
    ],
    "prefixes": [
      "1121121223232",
      "21111113331113"
    ],
    "range": [
      "3.9633564932331600000",
      "3.9633564932631601000"
    ],
    "edge": "3.96335649326316",
    "depth": 14,
    "bridge": "",
    "ties": [],
    "coupled": false
  },
  {
    "arms": [
      [
        "1121121211321",
        "111333"
      ],
      [
        "2111111",
        "331113"
      ]
    ],
    "prefixes": [
      "11211212113211",
      "21111113311133"
    ],
    "range": [
      "3.9633614313171799000",
      "3.9633614313471800000"
    ],
    "edge": "3.96336143131718",
    "depth": 14,
    "bridge": "3",
    "ties": [],
    "coupled": false
  },
  {
    "arms": [
      [
        "1231",
        "12"
      ],
      [
        "31112113211321112311231121",
        "111333"
      ]
    ],
    "prefixes": [
      "12311212121212",
      "31112113211321"
    ],
    "range": [
      "3.9703882707173700000",
      "3.9703882707473701000"
    ],
    "edge": "3.97038827074737",
    "depth": 14,
    "bridge": "3",
    "ties": [],
    "coupled": false
  },
  {
    "arms": [
      [
        "12311231121",
        "111333"
      ],
      [
        "31112",
        "23"
      ]
    ],
    "prefixes": [
      "12311231121111",
      "31112232323"
    ],
    "range": [
      "3.9704043902924299000",
      "3.9704043903224300000"
    ],
    "edge": "3.97040439029243",
    "depth": 14,
    "bridge": "",
    "ties": [],
    "coupled": false
  },
  {
    "arms": [
      [
        "13322",
        "213331"
      ],
      [
        "322",
        "213331"
      ]
    ],
    "prefixes": [
      "1332221333121",
      "3222133312133"
    ],
    "range": [
      "4.0600936249576300000",
      "4.0600936249876301000"
    ],
    "edge": "4.06009362498763",
    "depth": 14,
    "bridge": "",
    "ties": [
      -2
    ],
    "coupled": false
  },
  {
    "arms": [
      [
        "1332311111323112311132211132",
        "213331"
      ],
      [
        "322331332311111323112311132211132",
        "213331"
      ]
    ],
    "prefixes": [
      "13323111113231123111",
      "32233133231111132311"
    ],
    "range": [
      "4.0601173768734599000",
      "4.0601173768737089400"
    ],
    "edge": "4.06011737687346",
    "depth": 20,
    "bridge": "",
    "ties": [
      5
    ],
    "coupled": true
  }
];

function check(ok,msg){if(!ok) throw Error(msg);}
function expand([pre,per],n){return pre+per.repeat(n).slice(0,n);}
function show([a,b],up) {
  const scale=10n**26n, value=(a*scale+(up?b-1n:0n))/b,t=String(value);
  return t[0]+"."+t.slice(1);
}
function witness(q,L) {
  const rad=29, base=70, a=expand(q.arms[0],base),b=expand(q.arms[1],base);
  const ring=reverse(a)+"3"+b+q.bridge,w=ring.repeat(3),middle=ring.length+a.length,seen=new Set();
  for(const k of q.ties) {
    const [left,right]=q.arms;
    check(left[1].length===right[1].length,"unequal reflected periods");
    const range=Math.max(left[0].length,right[0].length)+Math.abs(k)+left[1].length;
    check(w[middle+k]==="3","tied center digit");
    for(let n=-range;n<=range;n++)check(w[middle+n]===w[middle+k-n],"reflection tie");
  }
  for(let i=ring.length;i<2*ring.length;i++){
    if(i===middle||q.ties.includes(i-middle)||w[i]!=="3")continue;
    const word=w.slice(i-rad,i+rad+1);
    if(seen.has(word))continue;
    seen.add(word);
    check(compare(central(word,rad)[1],L)<0,"noncentral seam or bulk: "+word);
  }
  return seen.size;
}
function located(q) {
  const a=expand(q.arms[0],100),b=expand(q.arms[1],100);
  check(a.startsWith(q.prefixes[0])&&b.startsWith(q.prefixes[1]),"endpoint root");
  return central(reverse(a)+"3"+b,a.length);
}
const gaps=[];
for(let i=0;i<endpoints.length;i+=2) {
  const a=endpoints[i].edge,b=endpoints[i+1].edge;
  check(compare(decimal(a),decimal(b))<0,"empty rational target");
  const x=explore([a,b,27,16000]);
  check(!x.words.length,"rational bridge unresolved");
  gaps.push([a,b,x.counts.length,Math.max(...x.counts)]);
}
const out=endpoints.map((q,i)=>{
  const right=Boolean(i%2), [lfix,rfix]=q.prefixes,[lo,hi]=q.range,edge=decimal(q.edge),[L,H]=located(q);
  check(compare(decimal(lo),L)<0&&compare(H,decimal(hi))<0,"candidate outside slice");
  check(compare(decimal(lo),edge)<0&&compare(edge,decimal(hi))<0,"rational bridge outside slice");
  check(right?compare(edge,L)<0:compare(H,edge)<0,"candidate on wrong side");
  const d=q.depth, x=explore([lo,hi,d,16000]);
  check(x.words.length&&x.counts.length===d,"root exhaustion");
  check(x.words.every(w=>reverse(w.slice(0,d)).startsWith(lfix)&&w.slice(d+1).startsWith(rfix)),"alternative fixed prefix");
  const model={lfix,rfix,hi,best:{A:q.arms[0],B:q.arms[1]}};
  let tests;
  if(!q.coupled) {
    tests=[deviation(model,lfix,0,right),deviation(model,rfix,1,right)];
  } else {
    const block="32233", length=block.length;
    check(right&&q.ties.length===1&&q.ties[0]===length&&rfix.startsWith(block),"two-peak root");
    const [pre,per]=q.arms[0];
    check(q.arms[1][0]===block+pre&&q.arms[1][1]===per,"symmetric two-peak arms");
    check(reverse(block.slice(0,-1))+"3"===block,"two-peak palindrome");
    // F is the decreasing CF map of block. Its positive denominator is
    // q+qprev*t, where q>1, so -1<F'(t)<0 for all t in [0,1].
    const [,den]=value(block,0n,1n);
    check(length%2===1&&den>1n,"two-peak bound needs a decreasing contraction");
    // Prove the outward tail of the left peak and the outward tail of the
    // right peak both >= the latter's common extremal value. At the right
    // peak the opposite fixed prefix consists of block and the left arm.
    const after=rfix.slice(length), opposite=block+lfix;
    const shifted={hi,rfix:opposite,best:model.best};
    tests=[deviation(model,lfix,0,true),deviation(shifted,after,0,true)];
  }
  check(tests.every(t=>!t.bad.length),"an improving first deviation survives");
  return {d,roots:x.words.length,arm:q.arms,range:[show(L,false),show(H,true)],deviations:tests.map(t=>[t.tests,t.asked]),windows:witness(q,L),ties:q.ties,coupled:q.coupled};
});
for(let i=1;i<endpoints.length;i++)check(compare(located(endpoints[i-1])[1],located(endpoints[i])[0])<0,"unordered endpoints");
console.log(JSON.stringify({gaps,endpoints:out},null,2));
