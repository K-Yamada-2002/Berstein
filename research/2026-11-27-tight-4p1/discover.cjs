const mesh = (function mesh(factor=1.00065,lower=7e-9,upper=1e-5,cap=100000, normalized=false,maxDepth=38,tolerance=0.00008){
const bans=["131","2132","3132","2312","2313"], base=[1,0,0,1], t=Math.SQRT2-1;
const mat=(m,d)=>[m[1],m[0]+d*m[1],m[3],m[2]+d*m[3]];
const v=(m,x)=>(m[0]*x+m[1])/(m[2]*x+m[3]);
const st=w=>w.slice(-3), allowed=s=>[1,2,3].filter(d=>!bans.some(b=>(s+d).endsWith(b)));
const gg=(s,lo)=>{let m=base;for(let i=0;i<30;i++){const ds=allowed(s);const d=lo===(i%2===0)?ds.at(-1):ds[0];m=mat(m,d);s=st(s+d)}return v(m,t)};
const H={};const padCache={};
const pad=s=>padCache[s]??=(s.endsWith("213")||s.endsWith("313")?"3":s.endsWith("231")?"1":"");
function get(m,s,w){
 const [p,q]=H[s]??=( [gg(s,true),gg(s,false)] );
 const z=pad(s),n=z?[...z].reduce((x,y)=>mat(x,+y),m):m;
 return [m,s,Math.min(v(m,p),v(m,q)),Math.max(v(m,p),v(m,q)),w,v(n,t),null];
}
const seed=w=>get([...w].reduce((m,d)=>mat(m,Number(d)),base),st(w),w);
const roots=["121","122"].flatMap(a=>["211","212"].map(b=>[seed(a),seed(b)]));
function children(z){const [m,s,,,w]=z;return z[6]??(z[6]=w.length>=maxDepth?[]:allowed(s).map(d=>get(mat(m,d),st(s+d),w+d)))}
const alpha=(11+Math.sqrt(13))/20, beta=(11-Math.sqrt(13))/20, h=x=>(x-alpha)/(x-beta);
const lam=-1/(100*alpha-37)**2;
const g=(x,y)=>{const a=h(x),b=h(1.1-y);return !normalized?x+y-1.1:((alpha-beta)*(a-b))/(normalized===1?(1-lam*a)*(1-lam*b):1);};
let worst=0,miss=0, del=0;
function find(tgt,eps){
  const stack=roots.slice();let n=0,pair;
  while(pair=stack.pop()){
   if(++n>cap)break;
   const [a,b]=pair, min=g(a[2],b[2]),max=g(a[3],b[3]);
   if(min>tgt+eps+4e-16||max<tgt-eps-4e-16)continue;
   if(Math.abs(g(a[5],b[5])-tgt)<eps){worst=Math.max(n,worst);return [a[4]+pad(a[1]),b[4]+pad(b[1]),a[5],b[5]];}
   const left=a[3]-a[2]>=b[3]-b[2];
   const c=children(left?a:b).map(z=>left?[z,b]:[a,z]).sort((p,q)=>Math.abs(g(q[0][5],q[1][5])-tgt)-Math.abs(g(p[0][5],p[1][5])-tgt));stack.push(...c);
  }
  worst=Math.max(n,worst);return null;
}
const result=[];
for(const sign of [1,-1])for(let d=lower;true;d*=factor){
   if(d>upper)d=upper;
   const w=find(sign*d,d*tolerance);if(!w){miss++;if(miss<4)result.push({miss:sign*d});}else result.push([sign*d,...w]);
   if(d===upper)break;
}
return {worst,miss,result};
});

const mode=process.argv[2]??"physical",top=+(process.argv[3]||"0.002289");
const range=mode==="physical"?[7e-9,top,0]:[7e-9,1e-5,mode==="first"?1:2];
const z=mesh(1.000035,range[0],range[1],60000,range[2],38,0.000012);
console.error(JSON.stringify({mode,miss:z.miss,first:z.result.filter(a=>a.miss),rows:z.result.length,worst:z.worst}));
process.stdout.write(z.result.filter(a=>!a.miss).map(([d,a,b])=>[d>0?"+":"-",a,b].join(" ")).join("\n")+"\n");

