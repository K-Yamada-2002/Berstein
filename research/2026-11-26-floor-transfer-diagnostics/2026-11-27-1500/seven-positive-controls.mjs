console.log(JSON.stringify((function(){

const gcd=(a,b)=>b?gcd(b,a%b):a;
const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);let g=gcd(a<0n?-a:a,b);return [a/g,b/g];}
const cmp=([a,b],[c,d])=>a*d-c*b;
const add=([a,b],[c,d])=>Q(a*d+b*c,b*d);
const mul=([a,b],[c,d])=>Q(a*c,b*d);
const div=([a,b],[c,d])=>Q(a*d,b*c);
const fold=(w,x)=>[...w].reduceRight(([a,b],d)=>[b,a+BigInt(d)*b],x);
const h=w=>[fold(w,Q(5,19)),fold(w,Q(19,24))].sort((a,b)=>cmp(a,b)<0n?-1:1);

const seeds=[["121111223","1213233",445829000,445830000,4400000],["12132221","1211111122",445853600,445854400,4400000],["12111121131","12132223",445818800,445819300,4400000],["12111121121","121322111",445820100,445820400,4400000]];
const x=Q(414213562373095048n,10n**18n), y=Q(414213562373095049n,10n**18n);
if(cmp(add(mul(x,x),mul(Q(2),x)),Q(1))>=0n||cmp(add(mul(y,y),mul(Q(2),y)),Q(1))<=0n)throw Error("root");
const bounds=w=>[fold(w,x),fold(w,y)].sort((a,b)=>cmp(a,b)<0n?-1:1);
const rev=s=>[...s].reverse().join("");
return seeds.map(([a,b,L,U,T])=>{
 const w=rev(a)+"3"+b, qL=Q(L,100000000),qU=Q(U,100000000), comp=Q(T,1000000);
 let h;
 for(let i=0;i<w.length;i++)if(w[i]==="3") {
   let [l,r]=bounds(rev(w.slice(0,i))),[p,q]=bounds(w.slice(i+1));
   const low=add(Q(3),add(l,p)),high=add(Q(3),add(r,q));
   if(i===a.length){if(cmp(low,qL)<=0n||cmp(high,qU)>=0n)throw Error("unhit");h=[low,high];}
   else if(cmp(high,comp)>=0n)throw Error("comp");
 }
 if(cmp(comp,qL)>=0n)throw Error("unsafe cap");
 return {a,b,ok:true,mark:h.map(p=>p.join("/"))};
});
})(),null,2));
