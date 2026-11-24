const census = (D,maxDigit=3)=>{
const n=Math.floor(Math.sqrt(D)), forms=new Map();
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
for(let B=-n;B<0;B++)for(let A=1;A<=n;A++){
 const P=B*B-D,C=P/(4*A);
 if(!Number.isInteger(C)||C>=0||gcd(gcd(A,B),C)!==1)continue;
 if(2*A-B<=0||(2*A-B)**2<=D)continue;
 if(2*A+B>0&&(2*A+B)**2>=D)continue;
 const F=[A,B,C], p=d=>A*d*d+B*d+C;
 let d=0;while(p(d+1)<0)d++;
 const next=[-p(d),-(2*A*d+B),-A];forms.set(String(F),{F,d,next});
}
const visited=new Set(),cycles=[];
for(const k of forms.keys()){
 if(visited.has(k))continue;
 let order=[],v=k;
 while(!visited.has(v)){visited.add(v);const t=forms.get(v);if(!t)throw Error("invalid "+v);order.push(t);v=String(t.next);}
 if(v!==k)throw Error("not a permutation "+v);
 cycles.push({period:order.map(t=>t.d).join(","),length:order.length,max:Math.max(...order.map(t=>t.d)),forms:order.map(t=>t.F)});
}
return {count:forms.size,cycles,ternary:cycles.filter(c=>c.max<=maxDigit)};
};

const gcd = (a,b) => b ? gcd(b,a%b) : Math.abs(a);
const seedDiscriminants = new Set();
for (let length=1; length<=3; length++) {
  for (let i=0; i<3**length; i++) {
    const word = i.toString(3).padStart(length,"0");
    const [a,b,c,d] = [...word].reduce(([a,b,c,d],digit) => {
      const k=1+Number(digit);
      return [b,a+k*b,d,c+k*d];
    }, [1,0,0,1]);
    const common = gcd(gcd(c,d-a),b);
    seedDiscriminants.add(((d-a)**2+4*b*c)/common**2);
  }
}

let cases=0, forms=0, bounded=0;
for (const D of seedDiscriminants) {
  for (let a=0; a<=4; a++) {
    for (let b=0; b<=4; b++) {
      const g=2**a*5**b, N=10000*D/g**2;
      if (!Number.isInteger(N) || ![0,1].includes(N%4)) continue;
      if (a>0 && D%8===5) continue;
      if (b>0 && [2,3].includes(D%5)) continue;
      if (b>1 && D%5===0 && D%25!==0) continue;
      const result=census(N);
      if (result.ternary.length) throw Error("Found a ternary cycle: D="+D+", g="+g);
      cases++;
      forms+=result.count;
      bounded+=result.cycles.flatMap(c=>c.period.split(",")).filter(d=>Number(d)<=3).length;
    }
  }
}
console.log({ discriminants:seedDiscriminants.size, cases, forms, bounded });
if (seedDiscriminants.size!==13 || cases!==47 || forms!==8256 || bounded!==5580) {
  throw Error("Unexpected census totals");
}
