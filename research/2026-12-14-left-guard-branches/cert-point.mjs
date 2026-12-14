/* Independent exact check of a specified rational hole in the fixed-mask chart. */
import fs from "node:fs";
import assert from "node:assert/strict";
const [dat,bitmap,degree]=process.argv.slice(2);
const raw=fs.readFileSync(dat,"utf8").trim().split(/\s+/), bits=fs.readFileSync(bitmap);
assert.equal(raw.shift(),"FREIMAN_DYADIC_GRAPH_V1");
let p=0;const z=()=>BigInt(raw[p++]), i=()=>Number(z());
const [n,e,L,w,ts,np,g0]=Array.from({length:7},i);
assert.equal(L,-w);assert.equal(ts,64);assert.equal(bits.length,8*n*n*w);
const unit=2n**48n;
const q=(x,y=1n)=>[BigInt(x),BigInt(y)];
const big=(s)=>q(...s.split("/"));
const add=([a,b],[c,d])=>q(a*d+b*c,b*d);
const sub=([a,b],[c,d])=>q(a*d-b*c,b*d);
const mul=([a,b],[c,d])=>q(a*c,b*d);
const div=([a,b],[c,d])=>q(a*d,b*c);
const neg=([a,b])=>q(-a,b);
const cmp=([a,b],[c,d])=>a*d-b*c;
const less=(a,b)=>cmp(a,b)<0n;
const ord=(a,b)=>Number(cmp(a,b)>0n)-Number(cmp(a,b)<0n);
const pow=([a,b],k)=>k>=0?q(a**BigInt(k),b**BigInt(k)):q(b**BigInt(-k),a**BigInt(-k));
const box=()=>[q(z(),unit),q(z(),unit)];
for(let k=0;k<ts;k++)box();
const pairs=Array.from({length:np},()=>[i(),i(),i()]);
const grid=Array.from({length:2*w+2},box), sides=[];
for(let k=0;k<n;k++){
    box(); const parity=i(),shape=box(),anchor=i(),N=i(),tails=Array.from({length:N},box);
    const moves=Array.from({length:e},()=>{const state=i();if(state<0)return null;
        const spine=i(),constant=i(),der=box();box();box();
        return {state,spine,constant,der,a:i(),b:i()};});
    sides.push({parity,shape,anchor,tails,moves});
}
assert.equal(p,raw.length);
function row(g,k){
    if(k>=0){g=g%n*n+Math.floor(g/n);k=-1-k;}
    return bits.readBigUInt64LE(8*(g*w+w+k));
}
const g=3440,k=-53,piece=4,j=9,X=sides[Math.floor(g/n)],Y=sides[g%n];
const r=big("879545326792827/2251799813685248"), x=big("216574981336829/562949953421312"),
      y=big("219724246974753/281474976710656");
const lo=q(116234,1000000), hi=q(116241,1000000);
assert(less(pow(q(509,500),16*k+piece),pow(r,16)) && less(pow(r,16),pow(q(509,500),16*k+piece+1)));
assert(row(g,k)>>BigInt(j)&1n);
assert(!less(x,X.shape[0])&&!less(X.shape[1],x)&&!less(y,Y.shape[0])&&!less(Y.shape[1],y));
function val(s,r,j){
    if(j===s.anchor)return [q(0),q(0)];
    const a=s.tails[s.anchor],z=s.tails[j], res=[];
    assert(!less(r,q(0))&&less(mul(r,z[1]),q(1))&&!less(a[0],q(0)));
    for(const A of a)for(const Z of z){
        const t=div(mul(sub(Z,A),add(q(1),mul(r,A))),add(q(1),mul(r,Z)));
        res.push(s.parity?neg(t):t);
    }
    res.sort(ord);return [res[0],res[3]];
}
function pre(s,r){
    const v=s.tails.map((_,j)=>val(s,r,j));
    return (m,h,edge)=>{
        const t=s.moves[m], z=q(h,64);
        return add(mul(sub(q(1),z),v[t.a][edge]),mul(z,v[t.b][edge]));
    };
}
const f=pre(X,x), h=pre(Y,y);
const sum=(i,j,k,side)=>add(f(i,k,side),mul(r,h(j,k,side)));
assert(less(sum(0,0,j,1),lo)&&less(hi,sum(0,0,j+1,0)));
if(Number(degree)){
    const old=new Set(pairs.filter(x=>!x[2]).map(x=>x.slice(0,2).join(",")));
    const length=i=>i<4?1:i<13?2:i<40?3:4;
    assert(e>=121);
    for(let i=1;i<121;i++)for(let j=1;j<121;j++)
        if(length(i)+length(j)<=Number(degree)&&!old.has([i,j].join(",")))pairs.push([i,j,0]);
}
let runs=0,over=0;
for(const [i,j,sp] of pairs){
    const U=X.moves[i],V=Y.moves[j];
    if(!U||!V||sp&&!(U.spine&&V.spine))continue;
    const [a,b]=U.constant&&U.constant===V.constant?[r,r]:
       [mul(r,div(V.der[0],U.der[1])),mul(r,div(V.der[1],U.der[0]))];
    let z=0n;
    for(let k=-w;k<w;k++)if(!less(b,grid[k+w][0])&&!less(grid[k+w+1][1],a))
        z|=row(U.state*n+V.state,k);
    for(let l=0;l<64;l++)if(z>>BigInt(l)&1n){
        let s=l+1;while(s<64&&(z>>BigInt(s)&1n))s++;
        ++runs;
        if(less(sum(i,j,l,0),hi)&&less(lo,sum(i,j,s,1)))++over;
        l=s-1;
    }
}
console.log(JSON.stringify({degree:Number(degree),runs,intersecting_hole:over,open_interval:[".116234",".116241"]}));
assert.equal(over,0);
