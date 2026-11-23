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

function check(ok,message){if(!ok)throw Error(message);}
function expand([prefix,period],length){return prefix+period.repeat(length).slice(0,length);}
const endpoints=[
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
    "floor": "3.9452945547596900000",
    "ties": [],
    "cut": [
      60,
      65
    ]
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
    "floor": "3.9453078935569299000",
    "ties": [],
    "cut": [
      60,
      64
    ]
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
    "floor": "3.9515484198103500000",
    "ties": [
      6
    ],
    "cut": [
      65,
      65
    ]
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
    "floor": "3.9515507574325599000",
    "ties": [],
    "cut": [
      65,
      60
    ]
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
    "floor": "3.9633564932331600000",
    "ties": [],
    "cut": [
      60,
      65
    ]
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
    "floor": "3.9633614313171799000",
    "ties": [],
    "cut": [
      65,
      64
    ]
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
    "floor": "3.9703882707173700000",
    "ties": [],
    "cut": [
      60,
      65
    ]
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
    "floor": "3.9704043902924299000",
    "ties": [],
    "cut": [
      65,
      60
    ]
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
    "floor": "4.0600936249576300000",
    "ties": [
      -2
    ],
    "cut": [
      64,
      64
    ]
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
    "floor": "4.0601173768734599000",
    "ties": [
      5
    ],
    "cut": [
      64,
      64
    ]
  },
  {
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
    "floor": "4.0805308119317079120",
    "ties": [],
    "cut": [
      62,
      64
    ]
  },
  {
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
    "floor": "4.0805308121887804125",
    "ties": [],
    "cut": [
      64,
      65
    ]
  },
  {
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
    "floor": "4.0806296333220346503",
    "ties": [],
    "cut": [
      64,
      62
    ]
  },
  {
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
    "floor": "4.0806297459497536736",
    "ties": [],
    "cut": [
      64,
      64
    ]
  },
  {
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
    "floor": "4.0806297464264099991",
    "ties": [],
    "cut": [
      62,
      62
    ]
  },
  {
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
    "floor": "4.0806297466845418755",
    "ties": [],
    "cut": [
      64,
      63
    ]
  },
  {
    "arms": [
      [
        "121133133",
        "3133"
      ],
      [
        "213212133",
        "3133"
      ]
    ],
    "floor": "4.0804929686013400000",
    "ties": [],
    "cut": [
      62,
      62
    ]
  },
  {
    "arms": [
      [
        "1211331132",
        "311132"
      ],
      [
        "2132133133",
        "3133"
      ]
    ],
    "floor": "4.0804999623589800000",
    "ties": [],
    "cut": [
      64,
      62
    ]
  }
];
const rad=29;
const reports=endpoints.map(q=>{
 const [left,right]=q.arms, floor=decimal(q.floor);
 const A=expand(left,84),B=expand(right,84),w=reverse(A)+"3"+B,middle=A.length;
 check(compare(central(w,middle)[0],floor)>0,"strict lower bracket at marked height");
 for(const k of q.ties){
  check(left[1].length===right[1].length&&w[middle+k]==="3","tied center");
  const extent=Math.max(left[0].length,right[0].length)+Math.abs(k)+left[1].length;
  for(let n=-extent;n<=extent;n++)check(w[middle+n]===w[middle+k-n],"reflected tied center");
 }
 let windows=new Set();
 for(let i=rad;i<w.length-rad;i++){
  if(i===middle||q.ties.includes(i-middle)||w[i]!=="3")continue;
  const window=w.slice(i-rad,i+rad+1);
  if(windows.has(window))continue; windows.add(window);
  check(compare(central(window,rad)[1],floor)<0,"nonmarked core or periodic phase");
 }
 const splice=q.arms.map(([_,period],s)=>{
  check(q.cut[s]>=2*rad+period.length,"insufficient preperiod before separator");
  const run=expand(["",period],q.cut[s]),f=run+"22";
  let checks=0;
  for(let i=run.length-rad;i<f.length;i++)if(f[i]==="3"){
    check(compare(central(f,i)[1],floor)<0,"unsafe splice to ternary tail");
    checks++;
  }
  return checks;
 });
 check(compare([35n,9n],floor)<0,"free-tail 3 cap");
 return {coreAndBulkWindows:windows.size,splice,ties:q.ties};
});
function dimensionCheck() {
 const code=["1","21","22","232","2332","23332"], one=[1n,0n,0n,1n];
 for(const w of code){
  check(!/13|31/.test(w)&&w[0]!=="3"&&w.at(-1)!=="3","language");
  check(code.every(v=>v===w||!v.startsWith(w)),"code prefix");
  const a=value(w,1n,3n),b=value(w,3n,4n);
  check([a,b].every(x=>compare(x,[1n,3n])>=0&&compare(x,[3n,4n])<=0),"invariant domain");
 }
 const mat=w=>[...w].reduce(([a,b,c,d],z)=>[b,a+BigInt(z)*b,d,c+BigInt(z)*d],one);
 const multiply=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
 let words=[one];
 for(let i=0;i<5;i++)words=words.flatMap(m=>code.map(w=>multiply(m,mat(w))));
 const grid=10n**9n, scaled=grid**10n*4n**11n;
 let sum=0n;
 for(const [,,c,d] of words){
   const denom=(3n*c+4n*d)**11n;
   let lo=0n,hi=grid+1n;
   while(hi-lo>1n){
     const m=(lo+hi)/2n;
     if(m**10n*denom<=scaled)lo=m;else hi=m;
   }
   sum+=lo;
 }
 check(sum>grid,"dimension pressure lower bound");
 return {branches:words.length,pressureFloor:String(sum),grid:String(grid),dimensionLower:"11/20"};
}

console.log(JSON.stringify({dimension:dimensionCheck(),reports},null,2));
