// Second replay of the prefix exclusion, deviations, and all noncentral
// windows. Print exact endpoints for an optional address after the first P.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";

const report = JSON.parse(readFileSync(new URL("verification.json", import.meta.url)));
const unit = 10n**60n;
const P = "3313", B = "313", digits = "123";
const flip = w => [...w].reverse().join("");
const ceil = (x, y) => (x+y-1n)/y;

// Directed integer rounding at every digit. No transfer matrices.
function cf(w,initial=[5n*unit/19n,ceil(19n*unit,24n)]) {
    let [lo,hi] = initial;
    for (const k of flip(w)) {
        const base = BigInt(k)*unit;
        [lo, hi] = [unit**2n/(base+hi), ceil(unit**2n, base+lo)];
    }
    return [lo, hi];
}

function height(w, i) {
    const l = cf(flip(w.slice(0,i))), r = cf(w.slice(i+1));
    return l.map((x,j) => BigInt(w[i])*unit+x+r[j]);
}

function force([u,v], [left,right]) {
    // Widen the two printed 30-digit truncations. Identify reflections.
    const lo = BigInt(left.replace(".",""))*10n**30n;
    const hi = (BigInt(right.replace(".",""))+1n)*10n**30n;
    assert(4080n*unit < lo*1000n && lo < hi && hi*1000n < 4081n*unit);
    let live = ["3"], hits = 0;
    for (let n=1; n<=24; n++) {
        const next = new Set();
        for (const w of live) for (const x of digits) for (const y of digits) {
            const raw = x+w+y;
            const z = raw < flip(raw) ? raw : flip(raw);
            const [a,b] = height(z,n);
            if (a>hi || b<lo) continue;
            if ([...z].some((d,i) => i!==n && d==="3" && height(z,i)[0]>hi)) continue;
            const l = flip(z.slice(0,n)), r = z.slice(n+1);
            if ((l.startsWith(u+P) && r.startsWith(v+P)) ||
                (l.startsWith(v+P) && r.startsWith(u+P))) hits++;
            else next.add(z);
        }
        live = [...next];
        if (!live.length) {
            assert(hits>0);
            return n;
        }
    }
    assert.fail("Unresolved branch");
}

function checkDeviations() {
    const seen = new Set();
    for (const context of ["13313","23313","33313","31213"]) {
        for (const [stem,cycle,min,skip] of [
            ["",P,false,null], [B,P,true,null], ["3312","1333",false,P],
            ["312","1333",true,B]
        ]) {
            const model = stem+cycle.repeat(6);
            for (let i=0; i<20; ++i) for (const d of digits) {
                const alternative = model.slice(0,i)+d;
                if (d===model[i] || (skip && alternative.startsWith(skip))) continue;
                const [a,b] = cf(alternative);
                const [c,e] = cf(model);
                assert(b<c || e<a);
                if (min ? e<a : b<c) continue;
                const w = (context+alternative).slice(-6);
                assert(height(w,4)[0]*1000n > 4081n*unit);
                seen.add(w);
            }
        }
    }
    assert.deepEqual([...seen].sort(), Object.keys(report.deviations).sort());
}

// Close the language of 9-windows by retaining the last eight digits at
// each block boundary. The two periodic phases have separate exits to 2.
function membership([u,v],letters=[P,B]) {
    const windows = new Set();
    function collect(w) {
        for (let i=0; i+9<=w.length; ++i) windows.add(w.slice(i,i+9));
    }
    const center = flip((u+P).slice(0,8))+"3"+(v+P).slice(0,8);
    for (let i=0; i<=8; ++i) if (i!==4) windows.add(center.slice(i,i+9));
    const states = {
        main: [...letters.map(w=>[w,"main"]),[P.repeat(2)+"33","cut"],["3312"+"1333".repeat(2),"cycle"],
               ["312"+"1333".repeat(2),"cycle"]],
        cycle: [["1333","cycle"],["","cut"]],
        cut: [["222222222",null]]
    };
    const todo = [[u+P,"main"],[v+P,"main"]], seen = new Set();
    while (todo.length) {
        const [w,k] = todo.pop();
        collect(w);
        const last = w.slice(-8);
        if (!k || seen.has(k+last)) continue;
        seen.add(k+last);
        for (const [tail,child] of states[k]) todo.push([last+tail,child]);
    }
    for (const w of windows) assert(height(w,4)[1]*100n < 408n*unit);
    return windows.size;
}

// Exact arithmetic in Q(sqrt(2805)). Triples have positive denominator.
const D = 2805n;
const gcd = (x,y) => {
    x = x<0n ? -x : x;
    y = y<0n ? -y : y;
    while (y) [x,y] = [y,x%y];
    return x;
};
function reduce(a,b,c) {
    assert(c);
    const g = gcd(gcd(a,b),c)*(c<0n?-1n:1n);
    return [a/g,b/g,c/g];
}
function prepend(word,[a,b,c]) {
    for (const digit of flip(word)) {
        const p = a+BigInt(digit)*c;
        [a,b,c] = reduce(c*p,-b*c,p*p-D*b*b);
    }
    return [a,b,c];
}
function add([a,b,c],[x,y,z]) {
    return reduce(a*z+x*c,b*z+y*c,c*z);
}
function cmp([a,b,c],[x,y,z]) {
    const p = a*z-c*x, q = b*z-c*y;
    if (p===0n && q===0n) return 0;
    return (p*p>D*q*q ? p : q)>0n ? 1 : -1;
}
function checkFloor(triple, decimal) {
    const n = BigInt(decimal.replace(".",""));
    assert(cmp(triple,[n,0n,10n**30n])>=0 && cmp(triple,[n+1n,0n,10n**30n])<0);
}
const t = [-45n,1n,26n], s = [-33n,1n,26n];
assert.deepEqual(prepend(P,t),t);
assert.deepEqual(prepend("1333",s),s);
const l = prepend(B,t), h = prepend("3312",s), v = prepend("312",s);
function gaps(family, address) {
    assert(/^[PB]*$/.test(address));
    const w = P+address.replace(/[PB]/g,z=>z==="P"?P:B);
    const [x,y] = family.prefixes;
    const value = (a,b) => add([3n,0n,1n],add(prepend(x+w,a),prepend(y+w,b)));
    const root = [value(t,t),value(l,l)].sort(cmp);
    const results = {};
    if (!address) root.forEach((r,i)=>checkFloor(r,family.root[i]));
    for (const [letter,z,m] of [[P,t,h],[B,l,v]]) {
        const inside = prepend(letter,l);
        const choices = [value(m,z),value(z,m)];
        const order = cmp(value(z,z),value(inside,inside));
        const index = cmp(...choices)===order ? 0 : 1;
        const gap = [value(inside,inside),choices[index]].sort(cmp);
        assert(cmp(root[0],gap[0])<0 && cmp(...gap)<0 && cmp(gap[1],root[1])<0);
        assert.equal(index+1,family.gaps[letter].changed_arm);
        if (!address) gap.forEach((r,i)=>checkFloor(r,family.gaps[letter].first_gap[i]));
        results[letter] = gap;
    }
    return results;
}

checkDeviations();
for (const family of report.gap_families) {
    const radius = force(family.prefixes,family.root);
    const count = membership(family.prefixes);
    assert.equal(count,family.membership.windows);
    gaps(family,"");
    console.log(family.prefixes.join("/"),"radius",radius,"windows",count);
    if (process.argv.length>2)
        console.log(JSON.stringify(gaps(family,process.argv[2]),(_,v)=>typeof v==="bigint"?String(v):v));
}

// Independent transfer comparison for the larger systems. Refine both
// sides simultaneously. Endpoint ratios are evaluated by integer division.
const larger = JSON.parse(readFileSync(new URL("larger.json",import.meta.url)));
const Z = [2654n*unit/10000n,30625n*unit/100000n];

function norm(w,x) {
    // Denominator of F_w at x/unit, with unit folded in.
    let y = unit;
    for (const k of flip(w)) [x,y] = [y,x+BigInt(k)*y];
    return y;
}

function forceChild([u,v],letters,target) {
    const [lo,hi] = cf(target,Z);
    const z = (lo+hi)/2n;
    const K = cf(P,Z).map(x=>[norm(v,x)**2n,norm(u,x)**2n]);
    function image([a,b],left) {
        // Signed shifts in units of |F'_{vW}(z)|. Sweep the corners
        // 1/4, 1/3 of the bottom row ratio box, and both scale factors.
        const values = [];
        for (const x of [a,b]) for (const d of [3n,4n]) {
            for (const [m,n] of left ? K : [[1n,1n]]) {
                values.push((x-z)*(d*unit+z)*m/((d*unit+x)*n));
            }
        }
        values.sort((x,y)=>x<y?-1:x>y?1:0);
        return [values[0]-1n,values.at(-1)+1n];
    }
    const sum = ([a,b],[c,d]) => [a+c,b+d];
    const [floor,ceiling] = sum(image([lo,hi],true),image([lo,hi],false));
    const four = letters.length===4;
    function cylinder(w) {
        let [a,b] = cf(w);
        for (const prefix of four ? ["",...letters] : [B]) if (w.startsWith(prefix)) {
            const [l,r] = cf(prefix,Z);
            if (l>a) a=l;
            if (r<b) b=r;
        }
        return a>b ? null : [a,b];
    }
    let live=[["",""]], matched=0;
    for (let depth=1; depth<=8; ++depth) {
        const next=[];
        for (const [x,y] of live) for (const d of digits) for (const e of digits) {
            const left=x+d, right=y+e;
            const a=cylinder(left), b=cylinder(right);
            if (!a || !b) continue;
            const [l,h] = sum(image(a,true),image(b,false));
            if (h<floor || l>ceiling) continue;
            if (left.startsWith(target) && right.startsWith(target)) matched++;
            else next.push([left,right]);
        }
        if (!next.length) {
            assert(matched>0);
            return depth;
        }
        live=next;
    }
    assert.fail("Could not force "+target);
}

for (const [index,family] of larger.families.entries()) {
    assert.deepEqual(family.prefixes,report.gap_families[index].prefixes);
    const letters = index===2 ? ["3","3123",B] : [P,B,"331213","31213"];
    const count = membership(family.prefixes,letters);
    assert.equal(count,family.membership.windows);
    const depths = letters.map(w=>forceChild(family.prefixes,letters,w));
    console.log(family.prefixes.join("/"),"larger system",depths,"windows",count);
}
