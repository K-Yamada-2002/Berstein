"""Exact conditional return test, with legal replacement of final digits."""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-28-projective"))
from cover import (J, Offer, Table, adj, forms, multiply, orient, point, raw,
                   replay, words)
sys.path.pop(0)

PAD = 10**10
BANS = ["1313","3131","21312"]


def derivative(chart, v):
    """Denominator coefficient in the centered coordinate."""
    a,b,c,d = chart
    assert a*d>b*c and a-v*b>0
    return (d*v-c)/(a-v*b)


def propagate(bounds, word):
    l,h = bounds
    for e in word:
        l,h = 1/(int(e)+h),1/(int(e)+l)
    return l,h


class Return(Table):
    def __init__(self, stem="mid", path=HERE):
        chart = (path/(stem+".json")).read_bytes()
        data = (path/(stem+".txt")).read_bytes()
        cfg = json.loads(chart)
        self.charts = list(map(tuple, cfg["charts"]))
        self.edges = cfg["edges"]
        self.labels = cfg["labels"]
        self.bans = cfg["bans"]
        self.unit = cfg["unit"]
        self.shapes = [tuple(F(r,self.unit) for r in row) for row in cfg["shapes"]]
        self.grid = cfg["grid"]
        self.depth = cfg["length"]
        self.memory = cfg["memory"]
        self.n = len(self.charts)
        self.width = len(cfg["cuts"])-1
        self.cuts = cfg["cuts"] + [self.unit-r for r in cfg["cuts"][-2::-1]]
        self.rho = [0]*self.n  # Only the first four Offer walls are used.
        assert self.bans == BANS
        self.sanity()
        self.rows,self.hints = [],[]
        for line in data.decode("ascii").splitlines():
            x, y = line.split("|")
            f = list(map(int,x.split()))
            assert len(f)%2 == 0 and all(0<=t<=self.grid for t in f)
            assert all(u<v for u,v in zip(f,f[1:]))
            self.rows.append(list(zip(f[::2],f[1::2])))
            hints = []
            for pair in y.split():
                u,v = pair.split("/")
                assert min(len(u),len(v))>=self.memory and set(u+v)<=set("123")
                assert 1<=len(u)+len(v)-2*self.memory<=self.depth
                hints.append((u,v))
            self.hints.append(hints)
        assert len(self.rows)==2*self.n**2*self.width
        self.digest = dict(chart=sha256(chart).hexdigest(), masks=sha256(data).hexdigest())
        self.stats = Counter()

    def sanity(self):
        s = self.unit
        assert s == 2**40 and 1<self.grid<PAD//4 and self.memory == 1
        assert len(self.labels)==len(set(self.labels))==len(self.edges)==len(self.shapes)==self.n
        m = max(map(len,self.bans))
        assert all(0<len(w)<m for w in self.labels)
        assert self.cuts[self.width]*2==s
        assert all(u<v for u,v in zip(self.cuts,self.cuts[1:]))
        assert 10*(PAD*self.cuts[0]-s)>PAD*s
        for i,(a,b,c,d) in enumerate(self.charts):
            assert self.state(self.labels[i])==i
            assert a*d-b*c>0 and all(c*p+d*q>0 for p,q in J)
            for (p,q),h in zip(J,[-1,1]):
                assert h*2*PAD*(a*p+b*q)>(PAD+2)*(c*p+d*q)
            l,h = self.shapes[i]
            assert 0<l<h<1
            assert all(abs(derivative(self.charts[i],v)) < F(1,20) for v in (l,h))
            for e,j in enumerate(self.edges[i],1):
                if j>=0:
                    x,y = propagate((l,h),str(e))
                    assert self.shapes[j][0]<=x<y<=self.shapes[j][1]
        for k in range(1,m):
            for w in words(k):
                i = self.state(w)
                if i>=0:
                    assert self.edges[i] == [self.state(w+e) for e in "123"]
        for i in range(self.n):
            assert self.pasts(i,self.memory)

    @lru_cache(None)
    def pasts(self,i,n):
        if not n:
            return [(i,"")]
        e = self.labels[i][-1]
        return [(h,w+e) for j in range(self.n) if self.edges[j][int(e)-1]==i
                for h,w in self.pasts(j,n-1)]

    @lru_cache(None)
    def limits(self,i,h,w,sign):
        x,y = propagate(self.shapes[h],w)
        low,high = sorted(sign*derivative(self.charts[i],v) for v in (x,y))
        return low,high

    def cell(self,k,a,b,ranges):
        s,d = self.unit,self.grid
        vs = []
        for side,delta in enumerate((-1,1)):
            q = PAD*self.cuts[k+side]+delta*s
            p = PAD*s-q
            for turn,(r,t) in enumerate(ranges):
                l,m = r.numerator,r.denominator
                n,v = t.numerator,t.denominator
                A,B,C = p*m*n+q*l*v, l*n, m*v
                for end,w in enumerate((a,b)):
                    x = (2*w-d)*PAD+2*d*(2*end-1)
                    y = 2*d*PAD
                    den = C*y*y-B*x*x
                    assert den>0
                    g = A*y*y+B*(p+q)*x*y
                    z = C*(p+q)*x*y+A*x*x
                    mask = (1<<side) | (4<<turn) | (16<<end)
                    vs.append(point((p*den,q*den,g,z),mask))
        return vs

    @lru_cache(None)
    def substitution(self,i,h,w,u):
        j = h
        for e in u:
            j = self.edges[j][int(e)-1]
            if j<0:
                return None
        s = (-1)**len(w)
        inv = tuple(s*t for t in adj(raw(w)))
        a = multiply(multiply(self.charts[i],inv),raw(u))
        return multiply(a,adj(self.charts[j])),j

    def check(self,row):
        i,j,sg,k = self.decode(row)
        self.stats["rows"] += 1
        self.stats["nonempty"] += bool(self.rows[row])
        self.stats["units"] += sum(b-a for a,b in self.rows[row])
        self.stats["bands"] += len(self.rows[row])
        for (h,w),(l,x) in product(self.pasts(i,self.memory),self.pasts(j,self.memory)):
            A = self.limits(i,h,w,1)
            B = self.limits(j,l,x,(-1)**sg)
            ranges = tuple(zip(A,B))
            todo = [self.cell(k,a,b,ranges) for a,b in self.rows[row]]
            self.stats["conditional"] += len(todo)
            for u,v in self.hints[row]:
                if not todo:
                    break
                left = self.substitution(i,h,w,u)
                right = self.substitution(j,l,x,v)
                if left is None or right is None:
                    continue
                a,r = left
                b,t = right
                length = len(u)+len(v)-2*self.memory
                flip = sg ^ (length%2)
                y = orient(b,(-1)**sg,(-1)**flip)
                sign = (-1)**(len(u)-self.memory)
                offer = Offer(self,r,t,flip,forms(a,y,sign))
                offer.walls = offer.walls[:4]
                todo = offer.subtract(todo)
                self.stats["peak"] = max(self.stats["peak"],len(todo))
                self.stats["moves"] += 1
                self.stats["length"] = max(self.stats["length"],length)
            assert not todo, (row,h,w,l,x,len(todo),todo[0])


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print(json.dumps(replay(Return(*sys.argv[1:])),sort_keys=True,indent=2))
