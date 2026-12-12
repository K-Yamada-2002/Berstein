"""Classify a neighborhood of the unequal center using rational bounds."""
from fractions import Fraction as F
from math import isqrt
import json
import sys

from project import PRIOR, LO, HI, U, V
sys.path.insert(0, str(PRIOR))
from departures import scale_tests
from verify import J, hull, matrix

S = F(isqrt(5*10**72), 10**36)
T = S+F(1, 10**36)
A, B = (S-1)/2, (T-1)/2
r, h = (3-T)/2, (3-S)/2
LOW = (413864378-10200*T)/97744919
HIGH = (413864378-10200*S)/97744919
EPS = F(1, 10**9)
DIGITS = "123"


def center():
    assert S**2 < 5 < T**2
    assert matrix(U) == (31, 80, 50, 129) and matrix(V) == (27, 89, 44, 145)
    values = []
    for word in U, V:
        a,b,c,d = matrix(word)
        x, y = 2*b-a, 2*d-c
        norm = y*y-5*c*c
        values.append((F(x*y-5*a*c, norm), F(a*y-x*c, norm)))
        assert a*d-b*c == -1
        assert 0 < 1/T-c/(c*A+d) <= 1/S-c/(c*B+d) < F(".192")
    (x,u),(y,v) = values
    assert (3+x+y,u+v) == (F(413864378, 97744919),-F(10200, 97744919))
    assert F("4.233893427305715012") < LOW < HIGH < F("4.233893427305715013")
    assert 2+2*J[1] < LOW-EPS and 4+F(2, 5) > HIGH+EPS
    assert 3+hull("1")[1]+hull("2")[1] < LOW-EPS
    assert F(".862") < ((50*A+129)/(44*B+145))**2
    assert ((50*B+129)/(44*A+145))**2 < F(".863")


def classify():
    todo = [("", "")]
    safe, high, cores = [], [], []
    for x,y in todo:
        l,m = hull(x)
        s,t = hull(y)
        if 3+m+t < LOW-EPS:
            safe.append((x,y))
            continue
        w = x[::-1]+"3"+y
        if any(3+hull(w[:i][::-1])[0]+hull(w[i+1:])[0] > HIGH+EPS
               for i,d in enumerate(w) if d == "3"):
            high.append((x,y))
            continue
        if any(x.startswith(u+"11111") and y.startswith(v+"11111")
               for u,v in [(U,V), (V,U)]):
            cores.append((x,y))
            continue
        assert len(todo) < 500 and max(len(x),len(y)) <= 14
        if m-l >= t-s:
            todo.extend((x+d,y) for d in DIGITS)
        else:
            todo.extend((x,y+d) for d in DIGITS)
    assert len(todo) == 319 and len(safe) == 97 and len(high) == 114
    assert sorted(cores) == sorted([(u+"11111",v+"11111") for u,v in [(U,V),(V,U)]])
    assert max(max(len(x),len(y)) for x,y in todo) == 14
    # Cut at a later core's center. An earlier 3 outside the fixed
    # inward suffix cannot even read the changed digit in this tree.
    for word in U,V:
        inward = "11111"+word[::-1]
        assert "131" not in "1"+inward+"1"
        for distance in range(len(inward)+1,15):
            assert all(len(arm)<distance or not arm[:distance-1].endswith(inward)
                       for leaf in safe+high+cores for arm in leaf)
    return dict(nodes=len(todo), safe=len(safe), high=len(high), cores=cores, radius=14), high, cores


def pad(high, cores):
    # Used only outside the final occurrence of a core.
    bans = {x[::-1]+"3"+y for x,y in high+cores}
    bans |= {w[::-1] for w in bans}
    def legal(w):
        return all(b not in w for b in bans)

    states = {b[:j] for b in bans for j in range(len(b)) if legal(b[:j])}
    def step(w):
        return max((s for s in states if w.endswith(s)), key=len)

    graph = {s: {d: step(s+d) for d in DIGITS if legal(s+d)} for s in states}
    sep = "2"*30
    assert max(map(len, bans)) <= len(sep)
    pads = {s: "" for s in states if legal(s+sep)}
    while True:
        update = {}
        for s in sorted(states-set(pads)):
            for d,t in graph[s].items():
                if t in pads:
                    update[s] = d+pads[t]
                    break
        if not update:
            break
        pads.update(update)
    assert all(legal(s+p+sep) for s,p in pads.items())
    rest = states-set(pads)
    dead = []
    while rest:
        assert all(t not in pads for s in rest for t in graph[s].values())
        removed = {s for s in rest if rest.isdisjoint(graph[s].values())}
        assert removed
        dead.append(len(removed))
        rest -= removed
    return dict(words=len(bans), states=len(states), padded=len(pads),
                max_pad=max(map(len,pads.values())), dead=dead, separator=len(sep))


def constants():
    scale_tests()
    n = 18
    l, u, b = F(".191"), F(".422"), F(".192")
    drift = b*u*h**5
    margin = F(".862")*l/(1+drift)-h*u/(1-drift)
    assert margin > F(".003")
    assert LO == F(".00275") and HI == F(".019") and HI*r**2 > LO
    assert h**2*F(".0192") < F(".003")
    assert h**n*F(".0192")/(50*A+129)**2 < EPS
    # The two truncation errors and the nonlinear denominators.
    clip = 2*5/(1+A+J[0])**2/(2+J[0])**2*F(".91")/r**2
    nonlinear = 2*b*u**2/(1-b*u*h**n)
    assert clip < F("3.6") and nonlinear < F(".07")
    assert 4*h**n < F(".000001") < LO-F(".0027")
    assert HI+F(".000001") < F(".0191")
    return dict(min_n=n, weight=["0.862", "0.863"], sign_margin="0.003",
                max_clip="3.6", max_nonlinear="0.07", coefficient=4)


def verify():
    center()
    tree, high, cores = classify()
    return dict(center="(413864378-10200*sqrt(5))/97744919", precision=str(EPS),
                classification=tree, ordinary=pad(high, cores), tangent=constants())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    print(json.dumps(verify(), indent=2))
