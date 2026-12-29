"""Match suffixes at each ordinary source. Check path, word and height data."""
from fractions import Fraction as F
import json
from math import isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-29-restart"))
import post
from post import G, D, old

VALUE = (F(189538541392331623,43960620846921441),
         -F(7214418020,43960620846921441), F(0))
BOUND = F("4.311552360426048341")


def expansions():
    """Zero-based original rule -> (source, extra suffix)."""
    out = [[(i,"") for i in row[0]] for row in old.SIMPLE]
    assert len(out) == 11
    out[4] = ([(i,"2") for i in old.SIMPLE[4][0]]
              + [(i,"112") for i in (8,27)]
              + [(i,"113") for i in (8,11,27)])
    out[8] = [(8,t) for t in ("121","1222","1223","13")]
    out[9] = [(19,t) for t in ("111","12","13")]
    out[10] = [(11,"111"),(11,"12")]
    return out


def compact():
    codes = set()
    for (states,a,w,b), choices in zip(old.SIMPLE,expansions()):
        assert "," not in b
        for i,tail in choices:
            assert i in states
            word = a+w+b+tail
            assert set(word) <= set("123")
            assert (i,word) not in codes
            codes.add((i,word))
    assert len(codes) == 29
    for i,w in codes:
        assert not any((i,w[:l]) in codes for l in range(len(w)))
    return tuple(((i,),"",w,"") for i,w in sorted(codes))


SIMPLE = compact()


def graph():
    return G.machine(G.q.chart_data(),SIMPLE)


def literals():
    # Attach minimal synchronizing suffixes to the new bans.
    step = G.q.chart_data()

    def ending(i,s=""):
        current = set(range(34))
        for d in s:
            current = {step[v][int(d)-1] for v in current} - {-1}
        if i not in current:
            return
        if len(current) == 1:
            yield s
            return
        assert len(s) < 12
        for d in "123":
            yield from ending(i,d+s)

    earlier = {(i,a+w+t) for v,a,w,b in post.SIMPLE for i in v for t in b.split(",")}
    codes = {(i,w) for (i,),_,w,_ in SIMPLE}
    assert all(any(j == i and a.startswith(w) for j,w in codes) for i,a in earlier)
    words = list(post.LITERALS)
    for i,w in sorted(codes-earlier):
        words.extend(s+w for s in ending(i))
    assert len(words) == len(set(words)) == 46
    return tuple(words)


def exact(x,y):
    a,b = D.g.arm(x,10)
    c,d = D.g.arm(y,10)
    assert (a,b) == (F(7218730,12228333),-F(2,12228333))
    assert (c,d) == (F(2592788730,3594980677),-F(2,3594980677))
    assert (3+a+c,b+d,F(0)) == VALUE
    return VALUE


def check():
    cap = G.guard(SIMPLE,exact)
    assert cap["graph_sha256"] == "c7da7b188239c1abd4f1dfc5c2f4191374161faf209f292adc15b08d615cde44"
    assert (cap["states"],cap["edges"],cap["candidates"]) == (143,349,98)
    assert cap["ties"] == [[48,57]]
    assert max(map(len,cap["pads"])) <= 4
    assert tuple(map(F,cap["exact"])) == VALUE
    nodes,edges = graph()
    step = {(i,d):j for i,d,j in edges}
    assert len(step) == len(edges)
    live = [1,32]
    for i in live:
        for d in (1,2,3):
            j = step.get((i,d),-1)
            if j >= 0 and j not in live:
                live.append(j)
    assert len(live) == 133 and 16 in live
    literal = D.literal.audit(literals(),SIMPLE)
    assert (literal["states"],literal["edges"]) == (279,672)
    assert literal["comparison"] == dict(paired_states=281, transitions=678)
    unit = 10**90
    a,b,_ = VALUE
    hi = a+b*isqrt(10*unit**2)/unit
    lo = hi+b/unit
    assert BOUND-F(1,10**18) < F(cap["lower"]) < lo < hi < F(cap["upper"]) < BOUND
    assert BOUND < post.BOUND-F(22,10**6)
    hull = literal["bound"]
    assert F(hull["fixed_upper"],hull["denominator"]) < lo
    assert hi < F(hull["arm_upper"],hull["denominator"]) < BOUND
    return dict(guard=cap,literal=literal,expansions=expansions(),reachable=len(live))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
