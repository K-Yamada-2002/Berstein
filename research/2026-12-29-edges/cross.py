"""Recheck heights by interval iteration and large dimension by a *lower* grid."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
import json

from trimgraph import EDGES, HERE

Q = 10**12


@lru_cache(None)
def lower_rows(n,d):
    assert n>=6
    h = F(11,20*n)
    line = []
    for k in range(n+1):
        y = 1/(d+F(1,4)+k*h)
        r = (y-F(1,4))/h
        j = min(int(r),n-1)
        lo,hi = 0,Q
        a = Q**11*y.numerator**14
        b = y.denominator**14
        while hi-lo>1:
            mid = (lo+hi)//2
            if mid**11*b<=a:
                lo = mid
            else:
                hi = mid
        assert lo**11*b<=a<hi**11*b
        factor = lo/(1+h*h)
        f = int(factor*(1+j-r))
        g = int(factor*(r-j))
        assert j>=0 and j<=r<=j+1 and f>=0 and g>=0
        line.append((j,f,g))
    return line


def positive(use,n):
    adj = defaultdict(list)
    for x in use:
        i,d,j = EDGES[x]
        adj[i].append((j,lower_rows(n,d)))
    v = {i:[Q]*(n+1) for i in adj}
    for step in range(30):
        w = {}
        for i,items in adj.items():
            s = [0]*(n+1)
            for j,row in items:
                z = v[j]
                for b,(r,f,g) in enumerate(row):
                    s[b] += f*z[r]+g*z[r+1]
            w[i] = [x//Q for x in s]
        if all(a<b for i in adj for a,b in zip(v[i],w[i])):
            return step+1
        if all(a>=b for i in adj for a,b in zip(v[i],w[i])):
            return 0
        v = w
    return 0


def height(use,lo):
    den = 10**45
    def both(reverse):
        # Lower/upper enclosure for min and for max, at every vertex.
        adj = defaultdict(list)
        for x in use:
            i,d,j = EDGES[x]
            if reverse:
                i,j = j,i
            adj[i].append((d*den,j))
        v = {i:(den//4,4*den//5,den//4,4*den//5) for i in adj}
        dd = den*den
        for _ in range(92):
            v = {i:(min(dd//(d+v[j][3]) for d,j in out),
                    min(-(-dd//(d+v[j][2])) for d,j in out),
                    max(dd//(d+v[j][1]) for d,j in out),
                    max(-(-dd//(d+v[j][0])) for d,j in out))
                 for i,out in adj.items()}
        return v
    a,b = both(False),both(True)
    at = [(i,j) for i,d,j in (EDGES[x] for x in use) if d==3]
    left = 3*den+max(b[i][2]+a[j][2] for i,j in at)
    right = 3*den+max(b[i][3]+a[j][3] for i,j in at)
    assert F(lo)*den<=left<=right<=(F(lo)+F(1,10**29))*den


def check():
    report = json.loads((HERE/"report.json").read_text())
    base = [set(map(int,line.split())) for line in (HERE/"graphs.txt").read_text().splitlines()]
    for u,entry in zip(base[:16],report["maximal"],strict=True):
        height(u,entry["lower"])
    data = report["dense"]
    hist = Counter()
    for i,removed,t in data["entries"]:
        u = base[16+i]-set(removed)
        height(u,data["levels"][t])
        for n in (16,48,144):
            a = positive(u,n)
            if a:
                hist[n] += 1
                break
        else:
            raise AssertionError((i,removed))
    assert sum(hist.values())==59
    return dict(sorted(hist.items()))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(check())
