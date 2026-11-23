// Independently written exact transfer-matrix audit. Run with node.
const DATA=[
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
const digits="123",unit=10n**19n;
const rat=s=>BigInt(s.replace(".",""));
const rr=s=>[...s].reverse().join("");
function matrix(s){
  let a=1n,b=0n,c=0n,d=1n;
  for(const x of s){const p=BigInt(x);[a,b,c,d]=[b,a+p*b,d,c+p*d]}
  return [a,b,c,d];
}
const cache=new Map();
function bounds(s){
  if(cache.has(s)) return cache.get(s);
  const [a,b,c,d]=matrix(s);
  const u=[a+4n*b,c+4n*d],v=[4n*a+5n*b,4n*c+5n*d];
  const out=s.length%2?[v,u]:[u,v];
  cache.set(s,out);
  return out;
}
function rg(s,t){
  const A=bounds(s),B=bounds(t);
  return A.map(([a,b],i)=>{const[c,d]=B[i];return [3n*b*d+a*d+b*c,b*d]});
}
const cp=([a,b],[c,d])=>a*d-b*c;
const test=(a,msg)=>{if(!a)throw Error(msg)};
const z=s=>[rat(s),unit];
function ht(w,j){return rg(rr(w.slice(0,j)),w.slice(j+1));}
function impossible(w,cover){
  for(let k=0;k<w.length;k++)
    if(w[k]==="3"&&cp(ht(w,k)[0],cover)>0n)return true;
  return false;
}
// Enumerate unquotiented roots, checking both orientations.
function extend(lo,hi,depth){
  const L=z(lo),U=z(hi);
  test(cp(L,[18n,5n])>0n&&cp(U,[22n,5n])<0n,"check alphabet");
  let V=["3"],i=1;
  for(;i<=depth&&V.length;i++){
    let W=[];
    for(const w of V)for(const a of digits)for(const b of digits){
      const q=a+w+b, [l,h]=ht(q,i);
      if(cp(h,L)<0n||cp(l,U)>0n)continue;
      if(!impossible(q,cp(h,U)<0n?h:U)) W.push(q);
    }
    V=W;
  }
  return {roots:V, depth:i-1};
}
function arm(p,q,n){return p+q.repeat(Math.ceil(n/q.length)).slice(0,n);}
function runSigned(P,other,[p,q],U,right){
  const mem=37,word=arm(p,q,100), span=q.length%2?2*q.length:q.length;
  let count=0,branches=0;
  for(let i=P.length;i<p.length+mem+span;i++)for(const d of digits){
    const s=(Number(d)-Number(word[i]))*(i%2?-1:1);
    if(right?s<=0:s>=0)continue;
    count++;
    const fst=i>=p.length+mem?word.slice(i-mem,i):rr(other)+"3"+word.slice(0,i);
    const base=fst+d;
    if(impossible(base,U))continue;
    branches++;
    for(const e of digits)for(const f of digits)
      test(impossible(base+e+f,U),"open deviation "+base+e+f);
  }
  return {count,branches};
}
for(let i=0;i<DATA.length;i+=2){
  const res=extend(DATA[i].edge,DATA[i+1].edge,30);
  test(!res.roots.length,"open bridge "+i);
  console.log("bridge",i/2+1,res.depth);
}
for(const [i,o] of DATA.entries()){
  const [P,Q]=o.prefixes,[lo,hi]=o.range,R=i%2===1,U=z(hi);
  const res=extend(lo,hi,17);
  test(res.roots.length>0&&res.depth===17,"no endpoint root");
  const fit=w=>rr(w.slice(0,17)).startsWith(P)&&w.slice(18).startsWith(Q);
  test(res.roots.every(w=>fit(w)||fit(rr(w))),"extra root");
  const A=arm(...o.arms[0],109),B=arm(...o.arms[1],109);
  test(A.startsWith(P)&&B.startsWith(Q),"specified arm prefix");
  const [low,high]=rg(A,B),L=z(lo),edge=z(o.edge);
  test(cp(low,L)>0n&&cp(U,high)>0n&&cp(edge,L)>0n&&cp(U,edge)>0n,"endpoint slice");
  test(R?cp(low,edge)>0n:cp(edge,high)>0n,"bridge edge side");
  console.log(i+1,res.roots.length,runSigned(P,Q,o.arms[0],U,R),runSigned(Q,P,o.arms[1],U,R));
}
