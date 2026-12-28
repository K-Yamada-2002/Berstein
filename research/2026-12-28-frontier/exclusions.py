"""Finite prefix exclusions for marked and repeated maximum heights."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
import json


if not __debug__:
    raise SystemExit("enable assertions")


def b(x):
    return F("4.366461816")+F(x)/10**12


@cache
def hull(word):
    if not word:
        return F(5,19), F(19,24)
    l,h = hull(word[1:])
    k = int(word[0])
    return 1/(k+h),1/(k+l)


def test(start, end, cap):
    l,h,c = b(start),b(end),F(cap)
    assert c < l <= h < F("4.49") and (h*h < 20 or l*l > 20)
    todo = [("","")]
    trace = Counter()
    lower = F(6)
    while todo:
        x,y = todo.pop()
        trace["visited"] += 1
        assert trace["visited"] < 20000
        trace["length"] = max(trace["length"],len(x)+len(y))
        a,A = hull(x)
        d,D = hull(y)
        if 3+a+d > h or 3+A+D < l:
            trace["mark"] += 1
            continue
        w = x[::-1]+"3"+y
        bound = F(4)
        for i,k in enumerate(w):
            if i == len(x) or k != "3":
                continue
            p,P = hull(w[:i][::-1])
            q,Q = hull(w[i+1:])
            if 3+p+q > h or 3+P+Q < l:
                bound = max(bound,3+p+q)
        if bound > c:
            trace["other"] += 1
            lower = min(lower,bound)
            continue
        trace["extend"] += 1
        for k in "123":
            u,v = (x+k,y) if A-a >= D-d else (x,y+k)
            n = min(len(u),len(v))
            if u[:n] > v[:n]:
                trace["symmetry"] += 1
                continue
            todo.append((u,v))
    assert lower > c and trace["visited"] + trace["symmetry"] == 1 + 3*trace["extend"]
    return dict(start=start,end=end,cap=cap,lower=str(lower),trace=dict(trace))


PROBES = (
    ("524.3072","524.30721","4.31185"),
    ("524.312","524.31201","4.311897"),
    ("524.33","524.33001","4.3119026"),
    ("526.7191","526.71911","4.3120458"),
    ("526.719095","526.7190950001","4.312075127915"),
    ("527.45","527.45001","4.31207512805"),
    ("53600","53600.01","4.31208140"),
    ("440000","440000.01","4.31223784"),
    ("4660000","4660000.1","4.31362828"),
    ("44030000","44030000.05","4.32224623"),
    ("55675465.687357","55675465.68735700001","4.32563046802168302"),
    ("117744450274.583601348","117744450274.583601348001","4.32755"),
    ("117744460000","117744460001","4.347365"),
)


if __name__ == "__main__":
    for k in "123":
        a,A = hull("")
        l,h = hull(k)
        assert a <= l < h <= A
    print(json.dumps([test(*probe) for probe in PROBES],indent=2))
