const mesh = (function mesh(factor=1.00065,lower=7e-9,upper=1e-5,cap=100000, normalized=false,maxDepth=38,tolerance=0.00008){
const bans=["131","132","231"], base=[1,0,0,1], t=Math.SQRT2-1;
const mat=(m,d)=>[m[1],m[0]+d*m[1],m[3],m[2]+d*m[3]];
const v=(m,x)=>(m[0]*x+m[1])/(m[2]*x+m[3]);
const st=w=>w.slice(-2), allowed=s=>[1,2,3].filter(d=>!bans.some(b=>(s+d).endsWith(b)));
const gg=(s,lo)=>{let m=base;for(let i=0;i<30;i++){const ds=allowed(s);const d=lo===(i%2===0)?ds.at(-1):ds[0];m=mat(m,d);s=st(s+d)}return v(m,t)};
const H={};for(const a of "123")for(const b of "123"){const s=a+b;H[s]=[gg(s,true),gg(s,false)];}
const get=(m,s,w)=>{const [p,q]=H[s];return [m,s,Math.min(v(m,p),v(m,q)),Math.max(v(m,p),v(m,q)),w,v(m,s==='13'?1/(3+t):t),null]};
const seed=w=>get([...w].reduce((m,d)=>mat(m,Number(d)),base),st(w),w);
const roots=["121","122"].flatMap(a=>["211","212"].map(b=>[seed(a),seed(b)]));
function children(z){const [m,s,,,w]=z;return z[6]??(z[6]=w.length>=maxDepth?[]:allowed(s).map(d=>get(mat(m,d),st(s+d),w+d)))}
const alpha=(11+Math.sqrt(13))/20, beta=(11-Math.sqrt(13))/20, h=x=>(x-alpha)/(x-beta); const g=(x,y)=>normalized?(alpha-beta)*(h(x)-h(1.1-y)):x+y-1.1;
let worst=0,miss=0, del=0;
function find(tgt,eps){
  const stack=roots.slice();let n=0,pair;
  while(pair=stack.pop()){
   if(++n>cap)break;
   const [a,b]=pair, min=g(a[2],b[2]),max=g(a[3],b[3]);
   if(min>tgt+eps+4e-16||max<tgt-eps-4e-16)continue;
   if(Math.abs(g(a[5],b[5])-tgt)<eps){worst=Math.max(n,worst);return [a[4]+(a[1]==='13'?'3':''),b[4]+(b[1]==='13'?'3':''),a[5],b[5]];}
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

const P = mesh(1.00045, 7e-9, 1e-5, 100000, false, 32, 0.00007);
const N = mesh(1.00045, 7e-9, 1e-5, 1000000, true, 38, 0.00008);
if (P.miss || N.miss || P.result.length !== 32296 || N.result.length !== 32296) throw Error('incomplete seed lists');

process.stdout.write([P.result,N.result].map(rows=>rows.map(([s,a,b])=>[s>0?'+':'-',a,b].join(' ')).join('\n')).join('\n\n')+'\n');
