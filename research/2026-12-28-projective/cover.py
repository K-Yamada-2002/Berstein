"""Exact replay of a strictly recurrent family of bilinear equations.

Each vertex is a primitive positive ray in (P,Q,G,Z), with a bit per
active face. Only integer operations are used in the polyhedron test.
"""
from __future__ import annotations

from collections import Counter
from functools import lru_cache
from hashlib import sha256
import json
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
J = ((1, 4), (4, 5))
PAD = 100_000  # add 1/PAD on each side of q and t
INFLATE = 10_000  # multiply the |G| bound by 1+1/INFLATE


def multiply(a, b):
    p, q, c, d = a
    x, y, z, w = b
    return p*x+q*z, p*y+q*w, c*x+d*z, c*y+d*w


def adj(a):
    x, y, z, w = a
    return w, -y, -z, x


def raw(word):
    m = 1, 0, 0, 1
    for e in word:
        assert e in "123"
        m = multiply(m, (0, 1, 1, int(e)))
    return m


def orient(a, sign, child):
    p, q, c, d = a
    return p*sign*child, q*sign, c*child, d


def forms(a, b, u):
    """Four rows of H -> u A^t H B, with H = ((G,P),(Q,-Z))."""
    x, y, c, d = a
    p, q, e, f = b

    def coeff(l, m, r, s, k):
        return k*l*s, k*m*r, k*l*r, -k*m*s

    return (coeff(x,c,q,f,u), coeff(y,d,p,e,u),
            coeff(x,c,p,e,u), coeff(y,d,q,f,-u))


def lc(a, x, b, y):
    return (a*x[0]+b*y[0], a*x[1]+b*y[1],
            a*x[2]+b*y[2], a*x[3]+b*y[3])


def point(x, flags):
    a, b, c, d = x
    g = gcd(a,b,c,d)
    assert g and a+b > 0
    return a//g, b//g, c//g, d//g, flags


def cut(poly, f):
    """Return the closed positive and negative halves of a 3-polytope.

    A touch without a strict sign change stays unsplit. No lower-dimensional
    fragments need separate handling since the desired union is closed.
    """
    a,b,c,d = f
    h = [a*x+b*y+c*z+d*w for x,y,z,w,_ in poly]
    if min(h) >= 0:
        assert max(h) > 0
        return poly, None
    if max(h) <= 0:
        return None, poly
    flags = 0
    for v in poly:
        flags |= v[4]
    fresh = (~flags) & (flags+1)
    high, low = [], []
    for v, t in zip(poly,h):
        if t == 0:
            w = (*v[:4], v[4] | fresh)
            high.append(w)
            low.append(w)
        elif t < 0:
            low.append(v)
        else:
            high.append(v)
            for w, s in zip(poly,h):
                if s >= 0:
                    continue
                common = w[4] & v[4]
                if common.bit_count() < 2:
                    continue
                r = point(lc(t,w,-s,v), common | fresh)
                high.append(r)
                low.append(r)
    assert min(len(high),len(low)) >= 4
    return high, low


def height(total, mix, target, a, b):
    # Z - (P+Q) a/b - G (a/b)^2.
    return lc(1,lc(b*b,target,-a*b,total),-a*a,mix)


def words(n):
    if n == 0:
        yield ""
    else:
        for w in words(n-1):
            for e in "123":
                yield w+e


class Table:
    def __init__(self, path=HERE, stem="ordinary"):
        chart = (path/(stem+".json")).read_bytes()
        data = (path/(stem+".txt")).read_bytes()
        cfg = json.loads(chart)
        self.charts = list(map(tuple, cfg["charts"]))
        self.edges = cfg["edges"]
        self.labels = cfg["labels"]
        self.bans = cfg["bans"]
        self.rho = cfg["radii"]
        self.unit = cfg["unit"]
        self.grid = cfg["grid"]
        self.depth = cfg["length"]
        self.n = len(self.charts)
        self.width = len(cfg["cuts"])-1
        self.cuts = cfg["cuts"] + [self.unit-r for r in cfg["cuts"][-2::-1]]
        self.sanity()

        self.rows = []
        self.hints = []
        for line in data.decode("ascii").splitlines():
            x, y = line.split("|")
            f = list(map(int,x.split()))
            assert len(f) % 2 == 0 and all(0<t<self.grid for t in f)
            assert all(u<v for u,v in zip(f,f[1:]))
            self.rows.append(list(zip(f[::2],f[1::2])))
            self.hints.append([tuple(pair.split("/")) for pair in y.split()])
        assert len(self.rows) == 2*self.n**2*self.width
        self.digest = dict(chart=sha256(chart).hexdigest(), masks=sha256(data).hexdigest())
        self.stats = Counter()

    def state(self, w):
        assert w and set(w) <= set("123")
        if any(v in w for v in self.bans):
            return -1
        return max((i for i,v in enumerate(self.labels) if w.endswith(v)),
                   key=lambda i: len(self.labels[i]))

    def sanity(self):
        s = self.unit
        assert s == 2**32 and 1 < self.grid < PAD//4
        assert self.bans == ["1313","3131","21312"]
        assert len(self.labels) == len(set(self.labels)) == len(self.edges) == len(self.rho) == self.n
        m = max(map(len,self.bans))
        assert all(0<len(w)<m for w in self.labels)
        assert self.cuts[self.width]*2 == s
        assert all(u<v for u,v in zip(self.cuts,self.cuts[1:]))
        assert 6*(PAD*self.cuts[0]-s)>PAD*s
        assert all(0<r and 50*r*(INFLATE+1) < s*INFLATE for r in self.rho)
        for i,(a,b,c,d) in enumerate(self.charts):
            assert self.state(self.labels[i]) == i
            assert a*d-b*c > 0 and all(c*p+d*q > 0 for p,q in J)
            # The inverse chart maps the padded diagonal into J.
            for (p,q),h in zip(J,[-1,1]):
                assert h*2*PAD*(a*p+b*q) > (PAD+2)*(c*p+d*q)
        # Testing the last m-1 symbols includes every possible longer history.
        for k in range(1,m):
            for w in words(k):
                i = self.state(w)
                if i < 0:
                    continue
                assert self.edges[i] == [self.state(w+e) for e in "123"]

    def decode(self, row):
        pair,k = divmod(row,self.width)
        pair,sg = divmod(pair,2)
        i,j = divmod(pair,self.n)
        return i,j,sg,k

    def address(self, i,j,sg,k):
        return (2*(i*self.n+j)+sg)*self.width+k

    @lru_cache(None)
    def branch(self, i, w):
        j = i
        for e in w:
            assert e in "123"
            j = self.edges[j][int(e)-1]
            assert j >= 0
        m = multiply(multiply(self.charts[i],raw(w)),adj(self.charts[j]))
        assert 2*PAD*m[3] > (PAD+2)*abs(m[2])
        return m,j

    def parent(self, i,j,k,a,b):
        s,d = self.unit,self.grid
        vs = []
        for side,delta in enumerate((-1,1)):
            q = PAD*self.cuts[k+side]+delta*s
            p = PAD*s-q
            r = (p*self.rho[j]+q*self.rho[i])*(INFLATE+1)
            v = s*INFLATE
            for turn,g in enumerate((-r,r)):
                for end,t in enumerate((a,b)):
                    x = (2*t-d)*PAD+2*d*(2*end-1)
                    y = 2*d*PAD
                    z = (p+q)*v*x*y+g*x*x
                    mask = (1<<side) | (4<<turn) | (16<<end)
                    vs.append(point((p*v*y*y,q*v*y*y,g*y*y,z),mask))
        return vs

    def check(self, row):
        i,j,sg,k = self.decode(row)
        todo = [self.parent(i,j,k,a,b) for a,b in self.rows[row]]
        self.stats["bands"] += len(todo)
        self.stats["units"] += sum(b-a for a,b in self.rows[row])
        self.stats["rows"] += 1
        self.stats["nonempty"] += bool(todo)
        for left,right in self.hints[row]:
            length = len(left)+len(right)
            assert 1<=length<=self.depth
            if not todo:
                break
            a,r = self.branch(i,left)
            b,t = self.branch(j,right)
            u = (-1)**len(left)
            flip = sg ^ (length%2)
            y = orient(b,(-1)**sg,(-1)**flip)
            offer = Offer(self, r,t,flip,forms(a,y,u))
            todo = offer.subtract(todo)
            self.stats["peak"] = max(self.stats["peak"],len(todo))
            self.stats["moves"] += 1
            self.stats["length"] = max(self.stats["length"],length)
        assert not todo, (row,len(todo),todo[0])


class Offer:
    def __init__(self, table, i,j,sg,transform):
        self.table = table
        self.i,self.j,self.sg = i,j,sg
        p,q,g,z = transform
        self.total = total = lc(1,p,1,q)
        self.q,self.g,self.z = q,g,z
        rad = lc(table.rho[j],p,table.rho[i],q)
        s = table.unit
        c = table.cuts[0]
        top = height(total,g,z,1,2)
        self.walls = (height(total,g,z,-1,2), tuple(-e for e in top),
                      lc(s,q,-c,total), lc(s,p,-c,total),
                      lc(1,rad,s,g), lc(1,rad,-s,g))
        self.planes = {}
        self.heights = {}
        self.rest = []
        self.changed = False

    def plane(self, a):
        if a not in self.heights:
            d = self.table.grid
            self.heights[a] = height(self.total,self.g,self.z,2*a-d,2*d)
        return self.heights[a]

    def apply(self, poly, k):
        t = self.table
        if k < t.width:
            idx = t.address(self.i,self.j,self.sg,k)
            mask = t.rows[idx]
        else:
            idx = t.address(self.j,self.i,self.sg,2*t.width-1-k)
            mask = t.rows[idx]
            if self.sg:
                mask = [(t.grid-b,t.grid-a) for a,b in reversed(mask)]
        for a,b in mask:
            mid,out = cut(poly,self.plane(a))
            if out:
                self.rest.append(out)
            if not mid:
                return
            poly,inside = cut(mid,self.plane(b))
            if inside:
                self.changed = True
            if not poly:
                return
        self.rest.append(poly)

    def split(self, poly, a,b):
        if a+1 == b:
            self.apply(poly,a)
            return
        m = (a+b)//2
        if m not in self.planes:
            t = self.table
            self.planes[m] = lc(t.unit,self.q,-t.cuts[m],self.total)
        right,left = cut(poly,self.planes[m])
        if left:
            self.split(left,a,m)
        if right:
            self.split(right,m,b)

    def subtract(self, todo):
        result = []
        for original in todo:
            self.rest = []
            self.changed = False
            poly = original
            for f in self.walls:
                poly,out = cut(poly,f)
                if not poly:
                    break
                if out:
                    self.rest.append(out)
            if poly:
                self.split(poly,0,2*self.table.width)
            if self.changed:
                result.extend(self.rest)
                self.table.stats["uses"] += 1
                self.table.stats["fragments"] += len(self.rest)
            else:
                result.append(original)
        return result


def replay(table):
    for row in range(len(table.rows)):
        table.check(row)
    assert table.stats["bands"] > 0
    return dict(**table.digest, width=table.width, height=table.grid, **table.stats)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print(json.dumps(replay(Table()),sort_keys=True,indent=2))
