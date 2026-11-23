const build = () => {
const rad=16770n;
const g=(a,b)=>{a=a<0n?-a:a;while(b){[a,b]=[b,a%b]}return a};
const q=(n,d=1n)=>{if(d<0n){n=-n;d=-d};const h=g(n,d);return[n/h,d/h]};
const A=(x,y)=>q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),N=x=>[-x[0],x[1]],M=(x,y)=>q(x[0]*y[0],x[1]*y[1]),I=x=>q(x[1],x[0]);
const z=q(0n),one=q(1n),rr=q(rad);
const E=(a,b=z)=>[typeof a==="bigint"?q(a):a,b];
const EA=(x,y)=>[A(x[0],y[0]),A(x[1],y[1])],EN=x=>[N(x[0]),N(x[1])],EM=(x,y)=>[A(M(x[0],y[0]),M(rr,M(x[1],y[1]))),A(M(x[0],y[1]),M(x[1],y[0]))];
const EI=x=>{const n=I(A(M(x[0],x[0]),N(M(rr,M(x[1],x[1])))));return [M(x[0],n),N(M(x[1],n))]};
const ED=(x,y)=>EM(x,EI(y)),sq=x=>EM(x,x),sgn=n=>n<0n?-1:n>0n?1:0;
const sgnE=([a,b])=>{const u=sgn(a[0]),v=sgn(b[0]);if(!u)return v;if(!v||u===v)return u;return u*sgn(A(M(a,a),N(M(rr,M(b,b))))[0])};
const EC=(x,y)=>sgnE(EA(x,EN(y))),sort=a=>a.sort(EC);
const root=n=>{let a=0n,b=1n;while(b*b<=n)b*=2n;while(b-a>1n){const m=(a+b)/2n;if(m*m<=n)a=m;else b=m}return a};
const F=1n<<48n,ten=10n**60n,t=root(rad*ten*ten);
const floor=([n,d])=>(n<0n?n-d+1n:n)/d,ceil=x=>-floor(N(x));
const dy=([a,b])=>{let l=q(t,ten),h=q(t+1n,ten);if(b[0]<0n)[l,h]=[h,l];return[floor(M(q(F),A(a,M(b,l)))),ceil(M(q(F),A(a,M(b,h))))]};
const bad=["31313","13131","31213","1212131","1312121"], P=[...new Set(bad.flatMap(w=>Array.from({length:w.length},(_,i)=>w.slice(0,i))))];
const suffix=w=>bad.some(b=>w.includes(b))?null:P.filter(s=>w.endsWith(s)).sort((a,b)=>b.length-a.length)[0];
const matrix=w=>{let a=1n,b=0n,c=0n,d=1n;for(const x of w){const i=BigInt(x);[a,b,c,d]=[b,a+i*b,d,c+i*d]}return[a,b,c,d]};
const cf=(w,x)=>{const [a,b,c,d]=matrix(w);return ED(EA(EM(E(a),x),E(b)),EA(EM(E(c),x),E(d)))};
const cyc=(s,min)=>{let w="",p=true;const seen=new Map;for(;!seen.has(s+":"+p);p=!p){seen.set(s+":"+p,w.length);const ds=["1","2","3"].filter(d=>suffix(s+d)!==null),d=min===p?ds.at(-1):ds[0];w+=d;s=suffix(s+d)}const i=seen.get(s+":"+p);return[w.slice(0,i),w.slice(i)]};
const exCache=new Map;
const extreme=(s,min)=>{const k=s+":"+min;if(exCache.has(k))return exCache.get(k);const [p,w]=cyc(s,min),[a,b,c,d]=matrix(w),D=(d-a)**2n+4n*b*c,h=root(D/rad);if(D!==rad*h*h)throw Error("radicand:"+w);const x=E(q(a-d,2n*c),q(h,2n*c));if(EC(cf(w,x),x)||EC(x,E(0n))<=0||EC(x,E(1n))>=0)throw Error("extreme");const y=cf(p,x);exCache.set(k,y);return y};
const sides=(p,u="")=>{const s=suffix(p+u);const out=sort([cf(u,extreme(s,true)),cf(u,extreme(s,false))]);return p.length%2?out.reverse():out};
const key=w=>suffix(w)+":"+w.length%2+":"+w.slice(-2);
const W=[[""]];for(let n=1;n<=7;n++)W.push(W[n-1].flatMap(w=>["1","2","3"].map(x=>w+x)));
const reps=new Map;for(let n=2;n<=7;n++)for(const w of W[n])if(suffix(w)!==null&&!reps.has(key(w)))reps.set(key(w),w);
const ks=[...reps.keys()].sort(),ix=k=>ks.indexOf(k);
const spine=p=>{const [a,b]=cyc(suffix(p),p.length%2===0);return (a+b.repeat(11)).slice(0,10)};
const ext=new Set(W.slice(0,5).flat());for(const p of reps.values())for(let n=0,s=spine(p);n<10;n++)for(const d of ["1","2","3"])ext.add(s.slice(0,n)+d);
const words=[...ext],pairs=[];for(let i=0;i<words.length;i++)for(let j=0;j<words.length;j++){const x=words[i].length,y=words[j].length;if(0<x+y&&x+y<=4)pairs.push([i,j,0]);else if(x===y&&0<x&&x<=10)pairs.push([i,j,1]);}
const rbox=p=>sort([q(1n,4n),q(4n,5n)].map(t=>cf(p.slice(-Math.max(2,suffix(p).length)).split("").reverse().join(""),E(t))));
const wid=(x,y,r,parity)=>ED(EM(EM(E(parity?-1n:1n),EA(y,EN(x))),EA(E(1n),EM(r,x))),EA(E(1n),EM(r,y)));
const sc=(x,y,r,[a,b,c,d])=>sq(ED(EA(E(1n),EM(r,x)),EA(EA(EM(EA(E(c),EM(r,E(a))),y),E(d)),EM(r,E(b)))));
const format=e=>dy(e).join(" ");
const rboxes=new Map(ks.map(k=>[k,rbox(reps.get(k))]));
const constIds=new Map,lines=[];let tr=0;
for(const k of ks){const p=reps.get(k),rs=rboxes.get(k),[x,y]=sides(p),ends=new Map,eo=new Map,s=spine(p);
for(const u of words){if(suffix(p+u)===null)continue;const ys=sides(p,u);eo.set(u,ys);for(const q of ys)if(!ends.has(String(q)))ends.set(String(q),[ends.size,q]);}
const widths=sort(rs.map(r=>wid(x,y,r,p.length%2)));
lines.push(dy(widths[0])[0]+" "+dy(widths[1])[1],[p.length%2,dy(rs[0])[0],dy(rs[1])[1],ends.get(String(x))[0],ends.size].join(" "),...[...ends.values()].map(e=>format(e[1])));
for(const u of words){if(!eo.has(u)){lines.push("-1");continue}const w=p+u,kc=key(w),dest=reps.get(kc),rc=rboxes.get(kc);if(suffix(dest)!==suffix(w))throw Error("child match");
const im=sort(rs.map(r=>cf([...u].reverse().join(""),r)));if(EC(rc[0],im[0])>0||EC(im[1],rc[1])>0)throw Error("child shape");
const bounds=sort(rs.map(r=>sc(x,sides(w)[0],r,matrix(u))));let tag=0;if(EC(bounds[0],bounds[1])===0){const v=String(bounds[0]);if(!constIds.has(v))constIds.set(v,constIds.size+1);tag=constIds.get(v)}
const branch=+(u.length>0&&u.length<=10&&u.slice(0,-1)===s.slice(0,u.length-1));
lines.push([ix(kc),branch,tag,dy(bounds[0])[0],dy(bounds[1])[1],0,F,0,F,...eo.get(u).map(e=>ends.get(String(e))[0])].join(" "));tr++;
}}
const l="1211",r="1311",ml=matrix(l),mr=matrix(r),rl=E(q(ml[2],ml[3])),rrt=E(q(mr[2],mr[3]));
const S=EM(E(q(ml[3]**2n,mr[3]**2n)),sq(ED(EA(E(1n),EM(rl,sides(l)[0])),EA(E(1n),EM(rrt,sides(r)[0])))));
const base=q(51n,50n),pw=i=>E(i>=0?q(51n**BigInt(i),50n**BigInt(i)):q(50n**BigInt(-i),51n**BigInt(-i)));
const ex=Array.from({length:281},(_,i)=>i-140).find(i=>EC(pw(i),S)<=0&&EC(S,pw(i+1))<=0);
for(const [w,r0] of [[l,rl],[r,rrt]]){const [lo,hi]=rbox(w);if(EC(lo,r0)>0||EC(r0,hi)>0)throw Error("root shape");}
const rootidx=(ix(key(l))*ks.length+ix(key(r)))*281+ex+140;
const header=["FREIMAN_DYADIC_GRAPH_V1",ks.length,words.length,-140,140,32,pairs.length,rootidx].join(" ");
const dat=[header,"0 "+F,...Array.from({length:31},(_,i)=>[BigInt(i)*F/32n,BigInt(i+2)*F/32n].join(" ")),...pairs.map(p=>p.join(" ")),...Array.from({length:282},(_,i)=>format(pw(i-140))),...lines].join("\n")+"\n";
const digits=w=>[...w].map(Number),rat=([n,d])=>d===1n?String(n):n+"/"+d;
const metadata={language:bad.join(","),forbidden:bad.map(digits),radicand:Number(rad),key_mode:"full-proper-prefix",memory:2,length:4,spine:10,grid:32,return_length:0,base:"51/50",low:-140,high:140,keys:ks.map(k=>{const [n,p,w]=k.split(":");return[digits(n),+p,digits(w)]}),prototypes:ks.map(k=>digits(reps.get(k))),extensions:words.map(digits),pairs,bands:[["0","1"],...Array.from({length:31},(_,i)=>[rat(q(BigInt(i),32n)),rat(q(BigInt(i+2),32n))])],root_words:[digits(l),digits(r)],root:rootidx,root_bin:ex,root_scale:[rat(S[0]),"0",rat(S[1]),"0"],transition_checks:tr,prehistory_interval:["1/4","4/5"],scope:"Exact geometry only; a closed family and root check are required."};
return {dat,metadata,rootidx,rootScale:S.map(String),ex,ids:[ix(key(l)),ix(key(r))],states:ks.length,words:words.length,pairs:pairs.length,tr,tagCount:constIds.size,stateLines:lines.length};
};
const start = Date.now();
const out = process.argv[2];
if (!out) throw Error('usage: node candidate.cjs output_prefix');
const fs = require('node:fs'), crypto = require('node:crypto');
const r = build();
fs.writeFileSync(out+'.dat',r.dat);
fs.writeFileSync(out+'.meta.json',JSON.stringify(r.metadata,null,2)+'\n');
const {dat,metadata,...summary}=r;
console.log(JSON.stringify({...summary,bytes:dat.length,sha256:crypto.createHash('sha256').update(dat).digest('hex'),seconds:(Date.now()-start)/1000}));

