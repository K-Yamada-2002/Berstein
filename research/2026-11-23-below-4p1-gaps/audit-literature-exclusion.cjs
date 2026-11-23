// Independently written exact transfer-matrix audit. Run with node.
const DATA=[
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
const digits="123",unit=10n**19n;
const rat=s=>BigInt(s.replace(".","").padEnd(20,"0"));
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
  const mem=41,word=arm(p,q,100), span=q.length%2?2*q.length:q.length;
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
  test(cp(z(DATA[i+1].edge),z(DATA[i].edge))>0n,"bridge order");
  const res=extend(DATA[i].edge,DATA[i+1].edge,30);
  test(!res.roots.length,"open bridge "+i);
  console.log("bridge",i/2+1,res.depth);
}
let previous=null;
for(const [i,o] of DATA.entries()){
  const [P,Q]=o.prefixes,[lo,hi]=o.range,R=i%2===1,U=z(hi);
  const D=o.depth,res=extend(lo,hi,D);
  test(res.roots.length>0&&res.depth===D,"no endpoint root");
  const fit=w=>rr(w.slice(0,D)).startsWith(P)&&w.slice(D+1).startsWith(Q);
  test(res.roots.every(w=>fit(w)||fit(rr(w))),"extra root");
  const A=arm(...o.arms[0],109),B=arm(...o.arms[1],109);
  test(A.startsWith(P)&&B.startsWith(Q),"specified arm prefix");
  const [low,high]=rg(A,B),L=z(lo),edge=z(o.edge);
  test(previous===null||cp(low,previous)>0n,"ordered endpoint brackets");
  previous=high;
  test(cp(low,L)>0n&&cp(U,high)>0n&&cp(edge,L)>0n&&cp(U,edge)>0n,"endpoint slice");
  test(R?cp(low,edge)>0n:cp(edge,high)>0n,"bridge edge side");
  let audits;
  if(!o.coupled) audits=[runSigned(P,Q,o.arms[0],U,R),runSigned(Q,P,o.arms[1],U,R)];
  else {
    const k=o.ties[0],J=Q.slice(0,k),[p,q]=o.arms[0], [a,b,c,d]=matrix(J);
    test(R&&k>0&&J.endsWith("3")&&rr(J.slice(0,-1))===J.slice(0,-1),"tied core geometry");
    test(o.arms[1][0]===J+p&&o.arms[1][1]===q,"tied witness geometry");
    test(a*d-b*c===-1n&&c>0n&&d>1n,"decreasing contraction F'(x)=-1/(cx+d)^2");
    // Each exterior is at least the common witness tail u0. For the larger exterior x,
    // its peak is >=3+x+F(x), increasing because -1<F'(x)<0.
    audits=[runSigned(P,Q,o.arms[0],U,true),runSigned(Q.slice(k),J+P,o.arms[0],U,true)];
  }
  const rad=34,N=94;
  const a=arm(...o.arms[0],N),b=arm(...o.arms[1],N),ring=rr(a)+"3"+b+o.bridge;
  const middle=ring.length+a.length, w=ring.repeat(3), tie=new Set(o.ties);
  for(const k of tie){
    const [x,y]=o.arms;
    test(x[1].length===y[1].length&&w[middle+k]==="3","tie periods and digit");
    const lim=Math.max(x[0].length,y[0].length)+Math.abs(k)+x[1].length+2;
    for(let j=-lim;j<=lim;j++)
      test(w[middle+j]===w[middle+k-j],"tied reflection at "+j);
  }
  test(o.arms.every(x=>N>=2*rad+x[1].length),"all period phases represented");
  let phases=0;
  for(let j=ring.length;j<2*ring.length;j++){
    if(w[j]!=="3"||j===middle||tie.has(j-middle)) continue;
    const t=w.slice(j-rad,j+rad+1);
    test(cp(ht(t,rad)[1],low)<0n,"undominated window");
    phases++;
  }
  console.log(i+1,res.roots.length,audits,phases);
}
