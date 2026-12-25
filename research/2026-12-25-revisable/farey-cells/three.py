"""Exact lower bounds for multiplicity outside the single-pair centers."""
import json
from pathlib import Path
import runpy
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product

base = runpy.run_path(str(Path(__file__).resolve().parent/"check.py"))
R, I, rng, fib, exact, alpha, s0, center, root = (
    base[k] for k in "R I rng fib exact alpha s0 center root".split())
PH = 1+alpha
B = PH.sq()
M = 19
NEAR = F(".057")
FAR = F(".398")
SMALL = F(".077")
BIG = F(".54")


def power(x, k):
    z = I(1)
    for _ in range(k):
        z *= x
    return z


def target(n):
    return 5*NEAR/power(B, n+1)


def leftover(init, good, minimum=3):
    """Keep closures of uncovered segments. Isolated uncovered points cannot occur."""
    events = []
    for a, b in good:
        if a < b:
            events.append((a, 1))
            events.append((b, -1))
    events.sort()
    c = 0
    ranges = []
    for t, inc in events:
        c += inc
        if inc == 1 and c == minimum:
            left = t
        if inc == -1 and c == minimum-1:
            if left < t:
                if ranges and ranges[-1][1] == left:
                    ranges[-1] = ranges[-1][0], t
                else:
                    ranges.append((left, t))
    ans = []
    for l, r in init:
        for a, b in ranges:
            if r <= a:
                break
            if b <= l:
                continue
            if l < a:
                ans.append((l, a))
            l = max(l, b)
            if r <= l:
                break
        if l < r:
            ans.append((l, r))
    return ans


def meets(init, win):
    a, b = win
    return a < b and any(l < b and a < r for l, r in init)


@lru_cache(None)
def fork(axis, order):
    l, r = axis
    x, y = l[-1], r[-1]
    if x.denominator+y.denominator > order:
        return (axis,)
    z = F(x.numerator+y.numerator, x.denominator+y.denominator)
    return fork((l, r+(z,)), order)+fork((l+(z,), r), order)


@lru_cache(None)
def consistent(axis):
    l, r = axis
    return max(exact(x, y, 1, -1) for x in l for y in r)


def projection(a, b):
    l = max(consistent(a), consistent(b))
    h = F("4.312")**2
    for x in a[0]:
        for y in b[0]:
            l = max(l, exact(x, y, 1, 1))
    if l <= h:
        for x in a[1]:
            for y in b[1]:
                h = min(h, exact(x, y, -1, -1))
    return l, h


def outside():
    full = ((F(0),), (F(1),))
    bands = [(F("4.1")**2, F("4.312")**2)]
    parents = [(full, full)]
    windows = []
    for m in [0]+list(range(4, M+2)):
        c = s0 if m == 0 else center(m+3, 3)
        rad = target(M if m == 0 else max(m+3, 8)).lo
        windows.append(((c.hi-rad)**2, (c.lo+rad)**2))
    stats = []
    for n in range(8, M+16):
        N = fib(n+1)
        pairs = []
        for a, b in parents:
            u, v = fork(a, N), fork(b, N)
            for x, y in (combinations_with_replacement(u, 2) if a == b else product(u, v)):
                if max(consistent(x), consistent(y)) > F("4.312")**2:
                    continue
                w = projection(x, y)
                if meets(bands, w):
                    pairs.append((x, y, w))
        bands = leftover(bands, (p[2] for p in pairs))
        parents = [(x, y) for x, y, w in pairs if meets(bands, w)]
        rem = leftover(bands, windows, 1)
        stats.append([n, len(bands), len(parents), len(rem)])
        if not rem:
            break
    assert not rem
    return stats


def outward(q):
    n = 10**18
    return R(F((q.lo*n)//1, n), F(-((-q.hi*n)//1), n))


def golden():
    # Widths measured in units of T_n^{-2}.
    e = power(B, M).inv().hi
    x, y = rng(1-e, 1+e), alpha*rng(1-e, 1+e)
    k = F(".236069")
    assert e < F("0.000000012")
    lo = F("4.236067")
    assert (s0+rng(-1, 1)*5*e).lo > lo
    assert 2/(lo+root(lo*lo-F(4, fib(M)**2)).lo) < k
    u, v = (1, 0), (0, 1)

    def add(a, b):
        return (a[0]+b[0], a[1]+b[1])

    @lru_cache(None)
    def den(f):
        return f[0]*x+f[1]*y

    @lru_cache(None)
    def los(f):
        s = (f[1]-alpha*f[0])/(den(f)*(x+alpha*y))
        return outward(s+k/den(f).sq()).hi

    @lru_cache(None)
    def his(f):
        s = (f[1]-alpha*f[0])/(den(f)*(x+alpha*y))
        return outward(s-k/den(f).sq()).lo

    @lru_cache(None)
    def cut(axis, stop):
        a, b, l, r = axis
        c = add(a, b)
        if den(c).lo > den(stop).hi:
            return (axis,)
        assert den(c).hi < den(stop).lo or c == stop
        left = (a, c, l, min(r, his(c)))
        right = (c, b, max(l, los(c)), r)
        return tuple(p for t in [left, right] if t[2] < t[3] for p in cut(t, stop))

    full = (u, v, los(u), his(v))
    parents = [(full, full)]
    bands = [(NEAR, FAR)]
    stats = []
    d = 1/((x+alpha*y)*(x+PH*y))-1/((PH*x+y)*(PH*PH*x+y))
    ep = NEAR/power(B, 3).hi
    for h in range(1, 15):
        stop = fib(h+1), fib(h)
        pairs = []
        for a, b in parents:
            xu, yv = cut(a, stop), cut(b, stop)
            for i, j in (combinations_with_replacement(xu, 2) if a == b else product(xu, yv)):
                w = (i[2]+j[2], i[3]+j[3])
                if meets(bands, w):
                    pairs.append((i, j, w))
        bands = leftover(bands, (p[2] for p in pairs))
        parents = [(i, j) for i, j, w in pairs if meets(bands, w)]
        rem = leftover(bands, [(d.hi-ep, d.lo+ep)], 1)
        stats.append([h, len(bands), len(parents), len(rem)])
        if not rem:
            break
    assert not rem
    return stats


def P(v):
    x, y = v
    return outward((x+y)/PH), outward(x/PH)


def U(v):
    x, y = v
    return outward((x+y)/PH), outward(y/PH)


def shift(v):
    x, y = v
    return 1/((x+alpha*y)*(x+PH*y))


def step(v, u):
    x, y = v
    a = outward((x+alpha*y)/(1+alpha.sq()))
    return outward(a+u*(x-a)), outward(a*alpha+u*(y-alpha*a))


def boxes(a, b):
    e = power(B, a).inv()*(-1)**a
    for _ in range(a, b):
        yield outward(e)
        e = -e/B
    yield outward(R(min(e.lo, (-e/B).lo), max(e.hi, (-e/B).hi)))


def double(v, w):
    for i, j in [(v, w), (w, v)]:
        yield P(U(i)), U(P(j)), outward(shift(i)-shift(P(j))/B)


TR = F(".2366")
DEG = rng(".9998", "1.0002")


def pos(v):
    x, y = v
    assert x.hi < DEG.lo and y.hi < DEG.lo and (x+y).lo > DEG.hi
    assert x.lo > y.hi and (x/y).hi < 3
    assert y.lo > F(".30")
    a = -alpha/(x*(x+alpha*y))
    b = a+1/(x*y)
    return a, b


def one(v):
    a, b = pos(v)
    x, y = v
    # Children toward x and y, shorten the second by one additional mediant.
    s = x+y
    r = x+2*y
    assert s.hi < (PH*DEG).lo and (s+x).lo > (PH*DEG).hi
    m, t = a+1/(x*s), b-1/(y*r)
    k = TR
    intervals = [((a+k/x.sq()).hi, (m-k/s.sq()).lo),
                 ((m+k/s.sq()).hi, min((b-k/y.sq()).lo, (t-k/r.sq()).lo))]
    assert all(l < h for l, h in intervals)
    return intervals


def propagate(v, w):
    def lower(i, j):
        x, y = i
        r = j[0]
        k = F(".2351")
        return pos(i)[0]+1/(x*(x+y))+k/(x+y).sq()+pos(j)[0]+k/r.sq()
    assert min(lower(v, w).lo, lower(w, v).lo) > F(".020")
    u, z = one(v), one(w)
    (a, b), (c, d), (e, f), _ = [(l+r, h+s) for (l, h), (r, s) in product(u, z)]
    assert a < F("-.25") and b > max(c, e) and min(d, f) > F(".66")
    assert F(".025") < min(c, e) < F(".094") and b > F(".20")
    assert (-B*rng("-.25", ".094")).inside("-.25", ".66")


def secondary():
    ct = 0
    for m in range(4, 9):
        assert (center(m+3, 3)+rng("-.001", ".001")).inside("4.23", "4.25")
    assert 5*BIG/power(B, 9).lo < F(".001")
    assert (s0+rng("-.002", ".002")).inside("4.23", "4.25")
    assert power(B, 5).inv().hi < F(".009")
    assert (-B.inv()).inside("-.382", "0") and B.sq().inv().hi < F(".146")
    assert (1+power(B, 9).inv()).inside(DEG.lo, DEG.hi)
    assert (1-power(B, 9).inv()).inside(DEG.lo, DEG.hi)
    assert (SMALL*B.sq()).hi < BIG and (NEAR*B.sq()).hi < FAR
    assert (B*B*B).hi < 18 and power(B, 4).lo > 46
    for j, r in enumerate(boxes(5, 11)):
        q = outward(1-r), outward(alpha+PH*r)
        head, tail, _ = next(double(q, q))
        for k, u in enumerate(boxes(1, 9)):
            if j+k == 0:
                continue
            a = step(head, u)
            b = step(tail, u)
            for v, w, _ in double(a, b):
                for t in boxes(0, 8):
                    propagate(step(v, t), step(w, t))
                    ct += 1
            shell(a, b)
    return ct


def wedges(axis, order):
    a, b = pos(axis)
    x, y = axis

    def rec(i, j, c, l, h):
        if h <= l:
            return []
        s = i+j
        if s.lo > order.hi:
            return [(l, h)]
        z = c+1/(i*s)
        u = rec(i, s, c, l, min(h, (z-TR/s.sq()).lo))
        w = rec(s, j, z, max(l, (z+TR/s.sq()).hi), h)
        if s.hi >= order.lo and (u or w):
            return [max(u+w, key=lambda b:b[1]-b[0])]
        return u+w
    return rec(x, y, a, (a+TR/x.sq()).hi, (b-TR/y.sq()).lo)


def shell(a, b):
    assert max((x/y).hi for x, y in (a, b)) < 2
    for v in (a, b):
        x, y = v
        assert (x+y).hi < (PH*DEG).lo and y.lo > F(".48")
    # A simultaneous return into the two guards.
    cor = [(s.hi-F(".66")/B.sq().hi, s.lo+F(".25")/B.sq().hi) for _, _, s in double(a, b)]
    l, h = max(z[0] for z in cor), min(z[1] for z in cor)
    assert SMALL < l < h < BIG
    rem = [(SMALL, l), (h, BIG)]
    for j in range(1, 4):
        o = power(PH, j)*DEG
        x, y = wedges(a, o), wedges(b, o)
        rem = leftover(rem, [(i+k, j+r) for (i, j), (k, r) in product(x, y)])
        if not rem:
            break
    assert not rem


def expand():
    # Q(w)-Q(v) in the two elementary errors, for Q(x,y)=(x+phi*y)(phi^2*x+y).
    # E and C are projections on the two eigenspaces of P.
    def E(v):
        x, y = v
        l = (x+alpha*y)/(1+alpha.sq())
        return l, alpha*l

    def C(v):
        return minus(v, E(v))

    def minus(v, w):
        return v[0]-w[0], v[1]-w[1]

    def plus(v, w):
        return v[0]+w[0], v[1]+w[1]

    def mul(t, v):
        return t*v[0], t*v[1]

    def form(v, w):
        x, y = v
        a, b = w
        return B*(x*a+x*b+y*a)+PH*y*b

    def raw(v):
        x, y = v
        return ((x+2*y)/B, (x+y)/B), ((2*x+y)/B, x/B)

    # At r=0 the two vectors have identical E-projections.
    r, u = rng("-.009", ".009"), rng("-.382", ".146")
    v1, w1 = raw((I(-1), PH))
    v0, w0 = raw((I(1), alpha))
    v = plus(v0, mul(r, v1))
    w = plus(w0, mul(r, w1))
    f1 = form(minus(E(w1), E(v1)), plus(E(w), E(v)))
    # Difference of first derivatives with respect to u. Use the affine
    # dependence on r before bounding the stable projections.
    vc, wc = plus(C(v0), mul(r, C(v1))), plus(C(w0), mul(r, C(w1)))
    f2 = 2*(form(wc, E(w))-form(vc, E(v)))+u*(form(wc, wc)-form(vc, vc))
    assert f1.inside("-12", "-11") and f2.inside("-.49", "-.36")


def limits():
    k = 1/s0
    r = 2/base["T"]
    v = r, alpha*r
    x, y = v
    a, b = pos(v)
    d = shift(v)-shift(P(v))/B
    assert d.inside(".279", ".28")
    m = a+1/(x*(x+y))
    left, right = a+k/x.sq(), b-k/y.sq()
    low, high = m-k/(x+y).sq(), m+k/(x+y).sq()
    assert (x+y).hi < PH.lo < PH.hi < (x+2*y).lo
    assert (2*left).hi < F("-.11") and (2*low).inside(".20", ".21")
    assert (left+high).inside(".061", ".064") and (low+right).lo > F(".28")
    assert (2*high).lo > F(".28")
    s = m-1/((x+y)*(2*x+y))
    t = m+1/((x+y)*(x+2*y))
    assert (x+2*y).hi < B.lo and (2*x+y).hi < B.lo
    assert (3*x+y).lo > B.hi and (2*x+3*y).lo > B.hi
    assert (s+k/(2*x+y).sq()+high).lo > F(".287")
    assert (t+k/(x+2*y).sq()+left).lo > F(".35")
    v = I(F(4, 5))
    w = alpha*v
    assert (v+2*w).lo > PH.hi
    tau = -2*alpha/(v*(v+alpha*w))+1/(v*(v+w))+k*(1/v.sq()+1/(v+w).sq())
    assert tau.inside(".07788", ".07789")
    length = (B+B.sq())*tau/6
    assert length.inside(".12295207", ".12295208")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    expand()
    limits()
    print(json.dumps(dict(guards=secondary(), golden=golden(), outside=outside()), indent=2))
