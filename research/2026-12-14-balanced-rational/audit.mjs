// Verify each paired substitution by preserving the bilinear sum equation.
// No graph search, cached products or input from the Python run.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {gunzipSync} from "node:zlib";
const data = gunzipSync(readFileSync(new URL("pairs.txt.gz",import.meta.url))).toString("utf8").trim().split("\n");
const gcd = (m,n) => n ? gcd(n,m%n) : m;
const wanted = new Set();
for (let d=1;d<=220;d++)
    for (let a=Math.ceil(41*d/10);a<=Math.floor(113*d/25);a++)
        if (gcd(a,d)===1) wanted.add(String(a)+"/"+String(d));

const letters = ["1","2","3"];
const words = n => n ? words(n-1).flatMap(w=>letters.map(d=>w+d)) : [""];
const reverse = w => [...w].reverse().join("");
function times(A,B) {
    const [a,b,c,d]=A, [e,f,g,h]=B;
    return [a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
}
const matrix = w => [...w].reduceRight((A,d)=>times([0n,1n,1n,BigInt(d)],A), [1n,0n,0n,1n]);
const transpose = ([a,b,c,d]) => [a,c,b,d];
const det = ([a,b,c,d]) => a*d-b*c;
const sumRow = w => {const [,,c,d]=matrix(w);return c+d;};
const sandwich = (M,l,r) => times(times(transpose(matrix(l)),M),matrix(r));
const F = ["131","2132","2312","2313","3132"];
const S = ["131"];
const ok = (s,bans) => bans.every(b=>!s.includes(b));
const J = [[5n,19n],[19n,24n]];
function image(w,[x,y]) {
    const [a,b,c,d]=matrix(w);
    return [a*x+b*y,c*x+d*y];
}
for (const d of letters) for (const p of J) {
    const [a,b]=image(d,p);
    assert(5n*b<=19n*a && 24n*a<=19n*b);
}
function height(l,r,cap) {
    for (const a of J) for (const b of J) {
        const [x,y]=image(l,a), [u,v]=image(r,b);
        assert(1000n*(3n*y*v+x*v+y*u)<cap*y*v);
    }
}
for (const [rules,cap] of [[F,4099n],[S,4234n]]) {
    for (const w of words(5)) {
        if (w[2]==="3" && ok(w,rules)) height(reverse(w.slice(0,2)),w.slice(3),cap);
        if (rules===F && ok(w,F) && /^(133|23)/.test(w))
            height(w[0]+"3",w.slice(2,4),cap);
    }
    if (rules===S) for (const w of words(3)) {
        if (w[1]==="3" && ok(w,S)) height(w[0],w[2],cap);
    }
    // Test all full three-digit suffixes, even beyond the proper-prefix states.
    const pieces=words(3).filter(w=>ok(w,rules)).map(w=>{
        const pad=["",...letters].find(d=>ok(w+d+"2222",rules));
        assert(pad!==undefined);
        return w+pad;
    });
    for (const l of pieces) for (const r of pieces) assert(ok(l+"2222"+reverse(r),rules));
}

let maximum=0n;
for (const row of data) {
    const cols=row.split(" ");
    assert.equal(cols.length,8);
    const [q,kind,u,v,p,r,t,s]=cols;
    assert(wanted.delete(q));
    assert(kind==="F" || kind==="S" || kind==="X" || kind==="Y");
    const [a,n]=q.split("/").map(BigInt);
    assert(1000n*a >= ((kind==="F"||kind==="Y")?4100n:4235n)*n);
    const bans=(kind==="F"||kind==="Y")?F:S;
    for (const [stem,i,j] of [[u,p,t],[v,r,s]]) {
        assert([stem,i,j].every(w=>/^[123]+$/.test(w)));
        assert((kind==="F"?/^(11|12|133|21|22|23)/:/^[12]/).test(stem));
        // Every forbidden factor has length at most four.
        let live=[kind==="X"?stem.slice(-2):stem];
        for (let k=0;k<4;++k) live=live.flatMap(w=>[w+i,w+j]);
        assert(live.every(w=> kind!=="Y" ? ok(w,bans) : bans.every(b=>
            Array.from({length:w.length-b.length+1},(_,i)=>i)
             .every(i=>i+b.length<=stem.length || w.slice(i,i+b.length)!==b))));
    }
    if (kind==="X" || kind==="Y") {
        // Check both orientations separately. The inward fraction runs
        // through the mark and the opposite stem before the unknown tail.
        for (const [arm,other] of [[u,v],[v,u]]) {
            for (let i=(kind==="Y"?0:1);i+(kind==="Y"?0:1)<arm.length;i++) {
                if (kind==="Y" ? arm[i]!=="3" : arm.slice(i-1,i+2)!=="131") continue;
                const left=reverse(arm.slice(0,i))+"3"+other;
                for (const l of J) for (const r of J) {
                    const [x,y]=image(left,l),[z,w]=image(arm.slice(i+1),r);
                    assert(1000n*n*(3n*y*w+x*w+y*z)<=(1000n*a-n)*y*w,[q,kind,arm,i].join(" "));
                }
            }
        }
    }
    // n(x+y) - (a-3n) = 0 in the original arm coordinates.
    const H=sandwich([0n,n,n,3n*n-a],u,v);
    assert(det(H)!==0n);
    for (const [l,h] of [[p,r],[t,s]]) {
        const M=sandwich(H,l,h);
        assert([1n,-1n].some(sign=>M.every((x,i)=>x===sign*H[i])));
    }
    assert(p[0]!==t[0]);
    const cost=sumRow(p)*sumRow(t);
    assert(cost<(1n<<50n));
    if (cost>maximum) maximum=cost;
    const A=matrix(p+p), B=matrix(t+t);
    assert(det(A)===1n && det(B)===1n && A.concat(B).every(x=>x>0n));
    const ba=times(B,A);
    assert(det(times(A,B).map((x,i)=>x-ba[i]))!==0n);
    const prefix=u+p.repeat(6);
    const [x,y]=image(prefix,J[0]), [z,w]=image(prefix,J[1]);
    const delta=x*w-z*y;
    assert(1000n*(delta<0n?-delta:delta)<y*w);
}
assert.equal(wanted.size,0);
console.log(data.length+" checked, maximum denominator product "+maximum);
