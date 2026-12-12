// Second spacing audit using dyadic intervals and raw words.
// Endpoint membership and exclusion in the supplied collars are checked
// separately by the two December 9 checkers.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";

const U = 1n<<84n;
const step = (d,[a,b]) => [U*U/(d*U+b),(U*U-1n)/(d*U+a)+1n];
let tail = [0n,U];
for (let i=0;i<48;i++) tail=step(2n,tail);
function peak(word) {
    assert(/^[123]+$/.test(word) && word.includes("3"));
    const digits = [...word].map(BigInt);
    const left = [tail];
    for (const d of digits) left.push(step(d,left.at(-1)));
    let suffix=tail, a=0n, b=0n;
    for (let i=digits.length-1; i>=0; --i) {
        if (digits[i]===3n) {
            const lo=3n*U+left[i][0]+suffix[0], hi=3n*U+left[i][1]+suffix[1];
            if (lo>a) a=lo;
            if (hi>b) b=hi;
        }
        suffix=step(digits[i],suffix);
    }
    assert(5n*a>18n*U);
    return [a,b];
}
function scaled(x, up) {
    const [a,b] = x.split(".");
    const d=10n**BigInt(b.length);
    return (BigInt(a+b)*U+(up ? d-1n : 0n))/d;
}

const input=JSON.parse(readFileSync(0,"utf8"));
const load=name=>JSON.parse(readFileSync(new URL(name,import.meta.url)));
const west=input.west.map(peak), fine=input.fine.map(peak);
let wide=0;
function check(points, file, scale) {
    const gaps=load(file);
    for (const {name,left,right} of gaps) {
        const [a,b]=left.collar, [x,y]=right.collar;
        const lo=scaled(x,false)-scaled(b,true);
        const hi=scaled(y,true)-scaled(a,false);
        assert(lo*scale>=U);
        if (lo*100000000n>=U) ++wide;
        else assert(hi*100000000n<U);
        points.push([scaled(a,false),scaled(b,true),name,0],
                    [scaled(x,false),scaled(y,true),name,1]);
    }
    points.sort((x,y)=>x[0]<y[0]?-1:x[0]>y[0]?1:0);
    let count=0;
    for (let i=1;i<points.length;++i) {
        const [a,b,k,side]=points[i-1], [x,y,j,end]=points[i];
        if (side===0) {
            assert(end===1 && k===j);
            ++count;
        } else assert((y-a)*scale<U);
    }
    assert.equal(count,gaps.length);
    return count;
}
assert(fine[0][1]<scaled("4.08062975",false));
assert(fine.at(-1)[0]>scaled("4.080631",true));
const w=west.filter(x=>x[1]<fine[0][0]);
assert(w.some(x=>x[1]<scaled("4.08",false)));
const coarse=check([...w,fine[0]],"coarse.json",100000000n);
const local=check([...fine],"gaps.json",10000000000n);
assert(coarse===9 && local===17 && wide===10);
console.log(JSON.stringify({coarse,local,wide}));
