"""Separate finite rectangle replay for the physical atom-50 example."""
from fractions import Fraction as F
from collections import deque
from independent_witness import cf, continuation, legal, S

ROOT = "122111112212122131111", "1113211232132112111111"
LO = F("4.343542983326462323320")
HI = F("4.343542983326462323342")
ENDS = (
    (F("4.3435429833264623233192389128368"),
     F("4.3435429833264623233192389128369")),
    (F("4.3435429833264623233421384604800"),
     F("4.3435429833264623233421384604801")))

def end(w, minimum):
    z = continuation(w[-9:], minimum == (len(w) % 2 == 0))
    return tuple(F(t, S) for t in cf(w+z))

def main():
    assert all(map(legal,ROOT))
    queue = deque([ROOT])
    groups=[[],[]]
    while queue:
        w,v=queue.popleft()
        lo=tuple(3+a+b for a,b in zip(end(w,True),end(v,True)))
        hi=tuple(3+a+b for a,b in zip(end(w,False),end(v,False)))
        if hi[1] < LO:
            groups[0].append(hi)
        elif lo[0] > HI:
            groups[1].append(lo)
        else:
            # An alternating choice; split by total depth parity at ties.
            i=(len(w)+len(v))%2
            assert len(w)+len(v)<100
            opts=[d for d in "123" if legal((v if i else w)+d)]
            assert opts
            queue.extend((w,v+d) if i else (w+d,v) for d in opts)
    assert all(groups)
    for g,f,e in zip(groups,(max,min),ENDS):
        assert e[0] < f(a for a,b in g) <= f(b for a,b in g) < e[1]
    print("terminal rectangles",*map(len,groups))
if __name__ == "__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    main()
