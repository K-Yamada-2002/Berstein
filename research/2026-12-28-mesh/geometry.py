"""Rational input for finite proximity: graphs, anchors, maps, error scales.

No compiled code is trusted to choose a transformation, an anchor or a
growth exponent outside these lists.  Only Python's standard library is used.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import ceil, floor
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-20-width"))
from chart import Chart, UNIT as U, digits, shape_image
sys.path.pop(0)

Z = 1 << 30
V = 1 << 58
BANS = {"five": ("131", "2132", "2312", "2313", "3132"), "one": ("131",)}
J = F(5, 19), F(19, 24)
W = "123"


def scaled_power(q, b):
    """Largest nonnegative integer whose b-th power is <= q."""
    assert b > 0 and q >= 0
    n = floor(q)
    l, h = 0, 1 << ((n.bit_length()+b-1)//b)
    while l+1 < h:
        mid = (l+h)//2
        if mid**b <= n:
            l = mid
        else:
            h = mid
    assert l**b <= q < (l+1)**b
    return l


@lru_cache(None)
def matrix(word):
    a, b, c, d = 1, 0, 0, 1
    for j in map(int, word):
        assert j in (1, 2, 3)
        a, b, c, d = b, a+j*b, d, c+j*d
    assert a*d-b*c == (-1)**len(word)
    return a, b, c, d


def cf(w, t):
    a, b, c, d = matrix(w)
    return F(a*t+b, c*t+d)


def ends(g, i):
    m, n, p, q = g.ends[i]
    return (F(m,U),F(n,U)), (F(p,U),F(q,U))


def shapes(g, i):
    return tuple(F(v,U) for v in g.shapes[i])


def ref(g, i):
    return sum(shapes(g, i))/2


def corr(r, r0, m, M):
    return (r-r0)*(M-m)/((1+r*m)*(1+r0*M))


def corrections(g, i, r):
    return [corr(u, ref(g,i), m, M) for u, m, M in product(r, *ends(g,i))]


def position(x, r, m, M):
    return (x-m)/(M-m)*(1+r*M)/(1+r*x)


def interval(v):
    return max(0, floor(min(v)*Z)), min(Z, ceil(max(v)*Z))


def paths(g, i, depth):
    yield "", i, 0
    cur = [("",i)]
    for ln in range(1, depth+1):
        nxt = []
        for w, a in cur:
            for k, j in enumerate(g.edges[a],1):
                if j < 0:
                    continue
                v = w + str(k)
                while g.edges[j].count(-1) == 2:
                    assert len(v) < 7
                    d, j = next((d,b) for d,b in enumerate(g.edges[j],1) if b>=0)
                    v += str(d)
                yield v,j,ln
                nxt.append((v,j))
        cur = nxt


def description(g, i, w, j, ln):
    if not w:
        assert i == j and not ln
        return j, 0, Z, Z, 0, 0, Z, Z, 0, 0
    left, right = ends(g,i)
    p, q = ends(g,j)
    r0 = ref(g,i)
    a, b, c, d = matrix(w)
    assert len(w)<=8
    # The ordered endpoints of the child in the parent's reference frame.
    def images(ts, r):
        return [position(cf(w,t), r, m, M) for t,m,M in product(ts,left,right)]
    u,v = interval(images(p,r0)),interval(images(q,r0))
    h = corrections(g,j,[(a*r0+c)/(b*r0+d)])
    # Exact relative width at both shape endpoints, then the interior bound.
    mins, maxs = [], []
    for r in shapes(g,i):
        lo, hi = images(p,r), images(q,r)
        if len(w)%2:
            lo,hi = hi,lo
        mins.append(min(hi)-max(lo))
        maxs.append(max(hi)-min(lo))
    l,r = shapes(g,i)
    w0 = max(0, floor(Z*min(mins)))
    w1 = min(Z, ceil(Z*(max(maxs)+(r-l)**2/16)))
    assert 0 < w0 <= w1 < Z
    assert u[1]<v[0] or v[1]<u[0]
    return j, ln, w0, w1, *u, *v, floor(min(h)*Z), ceil(max(h)*Z)


def entries(name):
    base = HERE.parent / "2026-12-13-shared-shapes" / "entries.json"
    menu = {}
    for row in json.loads(base.read_text()):
        if row["language"]==name:
            for group in (row["initial"], *row["supplements"]):
                for pair in group:
                    menu[pair] = None
    # Independently check the extra entries of projection-restarts as well.
    if name=="five":
        menu["1321/2232"] = None
    else:
        menu["1111111111111111113112/1111111111111111121132"] = None
        menu["1111111111311311/1111111112211212"] = None
        for pair in (HERE/"golden-stems.txt").read_text().splitlines():
            assert pair not in menu
            menu[pair] = None
    return list(menu)


def state(g,w):
    # The last D digits may include a ban that ends inside the stem.
    # Try available suffix states and test language inclusion separately.
    for k in range(len(w),g.memory-1,-1):
        key = g.key(digits(w[-k:]))
        if key in g.index:
            return g.index[key]
    raise ValueError(w)


def write(stream, name, params, inverse, menu=None):
    stride, bits, span, count, final = params
    assert 1<=stride<=128 and 1<=bits<=10 and 2<=span<=4
    assert 1<=count<=72 and 10<=final<=32 and 1<=inverse<=10**16
    g = Chart(BANS[name],48,160,'2.5',2)
    n = g.n
    # Width-ratio cuts rounded to rational values.  Each is a definition.
    k = 4*stride
    cuts = [scaled_power(F(Z**stride,2**j),stride) for j in range(k+1)]
    assert cuts[0]==Z and cuts[-1]==Z//16 and all(x>y for x,y in zip(cuts,cuts[1:]))
    levels = (final+2)*bits
    # A choice h has gain at least h/bits bits iff w_x w_y <= 2^(-2h/bits).
    gain = [scaled_power(F(Z**(2*bits),4**h),bits) for h in range(levels+1)]
    def emit(*row):
        print(*row, file=stream)
    emit(n, k, bits, span, count, levels, inverse, U, V, Z)
    emit(*cuts)
    emit(*gain)
    for d in range(levels+1):
        # All tolerances given by 4*2^(-d/bits), in geometric-mean units.
        # In these integer comparisons the physical *squared* widths use V^2.
        lim2 = scaled_power(F(V,4*inverse)**(2*bits)*4**d,bits)
        hi,lo = divmod(lim2,1<<60)
        assert hi<1<<63
        bridge = [scaled_power(F((64*Z*w)**bits,4**d),2*bits) for w in cuts[1:]]
        emit(hi,lo,*bridge)
    for i in range(n):
        for d,j in enumerate(g.edges[i],1):
            if j>=0:
                a,b = shape_image(g.shapes[i],d)
                assert g.shapes[j][0]<=a<=b<=g.shapes[j][1]
        eta = ceil(Z*max(map(abs,corrections(g,i,shapes(g,i)))))
        assert 0<=eta<=Z//20
        # Bounding shape-dependent differences uses eta/(1-eta)^2.
        slope = ceil(F(eta*Z*Z,(Z-eta)**2))
        emit(*g.edges[i],*g.shapes[i],*g.ends[i],eta,slope)
        p = list(paths(g,i,min(2,span-1))) if g.edges[i].count(-1)<2 else []
        emit(len(p))
        for w,j,ln in p:
            emit(*description(g,i,w,j,ln))
    pairs = entries(name) if menu is None else menu
    emit(len(pairs))
    for pair in pairs:
        x,y = pair.split("/")
        emit(x,state(g,x),y,state(g,y))
    return g,pairs


if __name__=="__main__":
    assert __debug__
    name, *values = sys.argv[1:]
    *params, inverse = map(int,values)
    write(sys.stdout,name,params,inverse)
