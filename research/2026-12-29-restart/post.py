"""Three more digits after a short alarm. Verify both presentations."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json

from build_restart import HERE
import eleven as old
from build_run import fork


D = old.d
G = D.guard
VALUE = (F(101250523917,23013804362),-F(2,157628797),-F(1,146))
BOUND = F("4.311575038801258890")
BEFORE = HERE.parent/"2026-12-28-period-cap/verification.json"
SIMPLE = fork.SIMPLE + (
    ((8,), "2", "11312112", "2131"),
    ((19,), "1", "21311231", "2131,2132"))
LITERALS = fork.LITERALS + tuple(
    w+"2113121122131" for w in ("111213","21213","31213")) + (
    "2211213112312131", "2211213112312132")


def expansions():
    """Profitable restrictions of occurrences in the legacy scan.

    For each old rule, collect (ordinary source, extra suffix).
    Project to suffixes only when testing the target at the parent.
    """
    result = []
    for k,(S,a,w,b) in enumerate(old.SIMPLE):
        if k == 10:
            result.append([])
            continue
        U,x,y,z = SIMPLE[k]
        assert set(U) <= set(S)
        assert (a,w) == (x,y)
        tails = z.split(",")
        assert all(r.startswith(b) for r in tails)
        result.append([(i,r[len(b):]) for i in U for r in tails])
    assert len(result) == 11
    assert result[8] == [(8,"131")]
    assert result[9] == [(19,"131"),(19,"132")]
    assert result[4] == [(i,"2") for i in (8,11,13,22,27,30,31)]
    for k in (0,1,2,3,5,6,7):
        assert result[k] == [(i,"") for i in old.SIMPLE[k][0]]
    return result


def exact(x,y):
    def read(arm):
        a,b,c,d = G.q.matrix(arm[1])
        t = (a-d)**2+4*b*c
        assert t in (1440,165)
        h = 10 if t == 1440 else 165
        return h,D.g.arm(arm,h)
    vals = dict(read(u) for u in (x,y))
    l,h = vals[10]
    p,q = vals[165]
    assert (l,h) == (F(113725068,157628797),-F(2,157628797))
    assert (p,q) == (F(99,146),-F(1,146))
    assert (3+l+p,h,q) == VALUE
    return VALUE


def graph():
    return G.machine(G.q.chart_data(),SIMPLE)


def check():
    expansion = expansions()
    cap = G.guard(SIMPLE,exact)
    assert cap["graph_sha256"] == "764f497508f7d91c1f4404e3478e60fd5fc2e85a1b574183e59e93136b9bcb70"
    assert (cap["states"],cap["edges"],cap["candidates"]) == (110,274,77)
    assert cap["ties"] == [[47,49],[60,68]]
    assert max(map(len,cap["pads"])) <= 4
    assert tuple(map(F,cap["exact"])) == VALUE
    nodes,edges = graph()
    pulses = {(i,d):j for i,d,j in edges}
    assert len(pulses) == len(edges)
    live = [1,32]
    for i in live:
        for d in (1,2,3):
            j = pulses.get((i,d), -1)
            if j >= 0 and j not in live:
                live.append(j)
    assert len(live) == 100 and 16 in live
    literal = D.literal.audit(LITERALS,SIMPLE)
    assert (literal["states"],literal["edges"]) == (178,436)
    assert literal["comparison"] == dict(paired_states=180, transitions=442)
    assert len(literal["extra"]) == 20
    unit = 10**90
    a,b,c = VALUE
    hi = a+b*isqrt(10*unit**2)/unit+c*isqrt(165*unit**2)/unit
    lo = hi+(b+c)/unit
    assert old.LOW < BOUND-F(1,10**18) < F(cap["lower"]) < lo < hi < F(cap["upper"]) < BOUND
    assert BOUND < old.d.old.HIGH
    hull = literal["bound"]
    assert F(hull["fixed_upper"],hull["denominator"]) < lo
    assert hi < F(hull["arm_upper"],hull["denominator"]) < BOUND
    r,s = map(F,json.loads(BEFORE.read_text())["proof"]["guard"]["exact"])
    assert r > 4 and s < 0
    t = r+s*isqrt(10*unit**2)/unit
    assert F(".00000156835321507902") < t+s/unit-hi < t-lo < F(".00000156835321507903")
    return dict(guard=cap,literal=literal,expansions=expansion,reachable=len(live))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
