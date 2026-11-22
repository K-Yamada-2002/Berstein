const [datPath, metaPath, maskPath] = process.argv.slice(2);
if (![datPath, metaPath, maskPath].every(Boolean)) throw Error('usage: node candidate-root.cjs candidate.dat candidate.meta.json family.alive.bin');
const fs = require('node:fs'), sha = require('node:crypto').createHash('sha256');
const dat = fs.readFileSync(datPath), meta = JSON.parse(fs.readFileSync(metaPath, 'utf8')), mask = fs.readFileSync(maskPath);
if (sha.update(dat).digest('hex') !== 'e04ef560bc3146c423ab55188ce318bf8167b3840eda1526fe8a8c6dcfa0006c') throw Error('unexpected DAT');
const result = (() => {
const F=["31313","13131","31213"], A=["1","2","3"], good=s=>F.every(w=>!s.includes(w));
const cf=(w,n,d)=>{for(let i=w.length-1;i>=0;i--)[n,d]=[d,BigInt(w[i])*d+n];return[n,d];};
const cmp=(x,y)=>x[0]*y[1]-x[1]*y[0], plus=(x,y)=>[x[0]*y[1]+x[1]*y[0],x[1]*y[1]], times=(x,y)=>[x[0]*y[0],x[1]*y[1]], inv=x=>[x[1],x[0]], sorted=x=>x.sort((a,b)=>cmp(a,b)<0n?-1:cmp(a,b)>0n?1:0);
const rev=s=>[...s].reverse().join("");
function cycleBounds(history,minimum,prefix){let w="";for(let i=0;i<56;i++){const ch=A.filter(d=>good(history+d));if(!ch.includes("2"))throw Error("dead end");let d=minimum===(i%2===0)?ch.at(-1):ch[0];w+=d;history=(history+d).slice(-4);}
return sorted([cf(prefix+w,0n,1n),cf(prefix+w,1n,1n)]);}
const Fpre=[...new Set(F.flatMap(w=>Array.from({length:4},(_,i)=>w.slice(0,i+1))))];
const state=w=>Fpre.filter(p=>w.endsWith(p)).reduce((a,p)=>Math.max(a,p.length),0), key=w=>[state(w),w.length%2,w.slice(-2)].join(",");let S=[""], ps={};for(let n=1;n<=5;n++){S=S.flatMap(s=>A.map(d=>s+d).filter(good));if(n>=2)for(const w of S)ps[key(w)]??=w;}
const keys=Object.keys(ps).sort();const assert=(x,s)=>{if(!x)throw Error(s);};
const root=["1212","1311"];let ids=[],ras=[],ad=[];
for(const w of root){const k=key(w),p=ps[k],shapeWord=rev(p.slice(-Math.max(2,state(p))));const rs=sorted([cf(shapeWord,1n,4n),cf(shapeWord,4n,5n)]);
 const r=cf(rev(w),0n,1n);assert(cmp(rs[0],r)<=0n&&cmp(r,rs[1])<=0n,"shape");ids.push(keys.indexOf(k));ras.push(r);
 ad.push(cycleBounds(w,true,"").map(x=>plus([1n,1n],times(r,x))));}
const scaleFactor=[ras[0][1]**2n,ras[1][1]**2n]; // unreduced finite reverse CF returns exact denominators
const inside=[times(ad[0][0],inv(ad[1][1])),times(ad[0][1],inv(ad[1][0]))];
const interval=inside.map(v=>times(scaleFactor,times(v,v)));
assert(cmp(interval[0],[51n**15n,50n**15n])>=0n&&cmp(interval[1],[51n**16n,50n**16n])<=0n,"bin");
const sums=[true,false].map(min=>root.map(w=>cycleBounds(w,min,w)).reduce((x,y)=>x.map((v,i)=>plus(v,y[i]))));
const endpoint=k=>[0,1].map(i=>plus([3n,1n],plus(times(sums[0][i],[32n-BigInt(k),32n]),times(sums[1][i],[BigInt(k),32n]))));
const lo=endpoint(4),hi=endpoint(6);
assert(cmp(lo[1],[451076864n,100000000n])<=0n&&cmp([451120708n,100000000n],hi[0])<=0n,"inward endpoints");
const pretty=r=>r.map(([n,d])=>Number(n*10n**15n/d)/1e15);
return {ids,rootGeometry:ids[0]*keys.length+ids[1],states:keys.length,rootBin:15,byte58917:((ids[0]*keys.length+ids[1])*281+155)*32+5,scale:pretty(interval),endpointLo:pretty(lo),endpointHi:pretty(hi),roundedBand:["4.51076864","4.51120708"]};
})();
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
if (meta.language!=='31313,13131,31213'||meta.radicand!==37161215||meta.grid!==32||meta.low!==-140||meta.high!==140||meta.memory!==2||meta.root!==1841||meta.root_bin!==15||meta.base!=='51/50'||meta.keys.length!==30||!same(meta.keys[0],[0,0,[1,2]])||!same(meta.keys[6],[1,0,[1,1]])||!same(meta.prototypes[0],[1,2])||!same(meta.prototypes[6],[1,1])||!same(meta.bands[5],['1/8','3/16'])) throw Error('unexpected metadata');
if(mask.length!==8092800 || mask.some(x=>x!==0&&x!==1)||mask[result.byte58917]!==1) throw Error('missing or invalid root-row membership');
console.log(JSON.stringify({rootRowPresent:true,...result,scope:'Root arithmetic and root bit only; full semantic and coverage audits required.'},null,2));
