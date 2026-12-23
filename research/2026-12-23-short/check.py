"""Two maximal symmetric seven-letter extensions of a subcritical shift."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"2026-12-20-levels"))
import levels

FORCED = "131 21322 21323 2313".split()
U = "123121"


def bans(extra):
    words = FORCED + extra.split()
    return sorted(set(words + [w[::-1] for w in words]))


BASE = bans(U)
LEFT = bans("1123121 2123121")
RIGHT = bans("1123121 1231212 1231213")


def hull(word):
    l,h = F(1,4), F(4,5)
    for d in word[::-1]:
        l,h = 1/(int(d)+h), 1/(int(d)+l)
    return l,h


def high(w,i):
    assert w[i]=="3"
    lo = 3+hull(w[:i][::-1])[0]+hull(w[i+1:])[0]
    assert lo>F(41,10)
    return str(lo)


def legal(w, forbidden):
    return not any(x in w for x in forbidden)


def background(name, forbidden, decimal):
    upper = levels.maximum(forbidden)
    assert upper["algebraic"] == [609,-31,26,110]
    assert F(upper["upper"])<F("4.09999")
    edges,hub = levels.graph(forbidden)
    coeff = [list(map(int,s.split())) for s in (HERE/(name+".poly")).read_text().splitlines()]
    s = F(decimal)
    return dict(bans=forbidden, maximum=upper, hub=hub,
                lower=levels.verify(edges,coeff,s,True),
                upper=levels.verify(edges,coeff,s+F(1,10**12),False))


def main():
    assert __debug__
    forced = {x:high(x,x.index("3")) for x in FORCED}
    base = background("base",BASE,"0.649110741755")
    left = background("left",LEFT,"0.649535624842")
    right = background("right",RIGHT,"0.650277769704")
    assert all(any(w in b for w in BASE) for b in LEFT+RIGHT)
    # Every old seven-block used below occurs in a two-sided base point.
    assert legal("2"*8+"2112312"+"2"*8,BASE)
    conflicts = {}
    for w in ("1321231212","2221231213"):
        assert legal("2"*8+w[:-2]+"2"*8,BASE)
        extra = [w[-8:-1],w[-7:]]
        assert extra == ["2123121",U+w[-1]]
        conflicts[w] = dict(added=extra, lower=high(w,len(w)-5))
    # Distinguish the two seven-step shifts and the six-step hull.
    period = "2112312312113"
    seq = period*9
    assert legal(seq,LEFT) and not legal(seq,BASE)
    assert legal("2"*8+"21231211"+"2"*8,RIGHT)
    assert not legal("2"*8+"21231211"+"2"*8,LEFT)
    assert not legal("2"*8+"1231231212"+"2"*8,RIGHT)
    assert legal("2"*8+"1231231212"+"2"*8,LEFT)
    assert "2112312" in seq and U in seq
    lo,hi = [],[]
    for j in range(4*len(period),5*len(period)):
        if seq[j]=="3":
            a,b = hull(seq[:j][::-1])
            c,d = hull(seq[j+1:])
            lo.append(3+a+c)
            hi.append(3+b+d)
    assert F("4.08019193") < max(lo) <= max(hi) < F("4.08019194")
    print(json.dumps(dict(forced=forced, splice=high("21123121",4), conflicts=conflicts,
                     period=period, period_upper=str(max(hi)), base=base,left=left,right=right),indent=2))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    main()
