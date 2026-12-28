"""A near-maximal height may recur. Outside its band use the lower cap."""
from fractions import Fraction as F
from functools import cache
import json
from pathlib import Path
import sys


if not __debug__:
    raise SystemExit("enable assertions")
HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "2026-12-28-rewrite"
sys.path.insert(0, str(BASE))
import optimum as o

LO = F("4.519448969992235298")
HI = F("4.519448969992235301")
CAP = o.HIGH


@cache
def hull(w, alphabet):
    if not w:
        return (F(1,5), F(5,6)) if alphabet == 4 else (F(5,19), F(19,24))
    lo,hi = hull(w[1:],alphabet)
    return 1/(int(w[0])+hi),1/(int(w[0])+lo)


def paired():
    # A 4-run must have length exactly two. Its two heights are
    # 4+x+1/(4+y), 4+y+1/(4+x) where x,y are the exterior fractions.
    a,b = hull("",4)
    # The height cap at either adjacent 4 bounds the fraction beyond it.
    z = HI-4-1/(4+b)
    assert a < z < b
    assert 4+2/(3+b)>HI and 4+2/(4+z)>CAP and 4+2/(4+a)<LO
    assert 4+1/(3+b)+1/(4+b)>CAP
    # The difference of the two heights has magnitude >= |x-y|.
    # Hence the diagonal function on either arm is within HI-LO of the band.
    def diagonal(x):
        return 4+x+1/(4+x)
    errors = HI-LO
    above,below = [],[]
    for i in "1234":
        for j in "1234":
            l,h = hull(i+j,4)
            if diagonal(h)<LO-errors:
                below.append(i+j)
            else:
                assert diagonal(l)>HI+errors
                above.append(i+j)
    return dict(above=above,below=below)


def forced():
    # Marked site and *every* other site may be in [LO,HI].
    def allowed(block,i):
        a,b = hull(block[:i][::-1],3)
        c,d = hull(block[i+1:],3)
        return 3+a+c <= CAP or (3+b+d >= LO and 3+a+c <= HI)
    todo = [("","")]
    counts = []
    for k in range(1,29):
        nxt = []
        for left,right in todo:
            for u in "123":
                x = left+u
                a,b = hull(x,3)
                for v in "123":
                    y = right+v
                    if y<x:
                        continue
                    c,d = hull(y,3)
                    if 3+a+c>HI or 3+b+d<LO:
                        continue
                    block = x[::-1]+"3"+y
                    if all(allowed(block,i) for i,digit in enumerate(block)
                           if digit=="3" and i!=k):
                        nxt.append((x,y))
        counts.append(len(nxt))
        todo = nxt
    assert len(todo)==3
    assert all(x.startswith(o.A+"1"*o.N) and y.startswith(o.B+"1"*o.N)
               for x,y in todo)
    return dict(counts=counts, survivors=todo)


def proof():
    for m in (3,4):
        l,h = hull("",m)
        assert all(l<= hull(str(i),m)[0]<hull(str(i),m)[1]<=h for i in range(1,m+1))
    assert LO < o.T-o.RADIUS < o.T+o.RADIUS < HI
    assert F("4.38") < o.C-336*o.RADIUS < o.C < CAP < LO
    assert o.C+336*o.RADIUS < LO
    assert o.check()==json.loads((BASE/"entries.json").read_text())["optimum"]
    return dict(lower=str(LO),upper=str(HI),cap=str(CAP),
                fours=paired(),ternary=forced())


if __name__=="__main__":
    print(json.dumps(proof(),indent=2))
