"""Fibonacci cuts in the exact Farey test. All decisions use rational arithmetic."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import gcd, isqrt
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
lib = runpy.run_path(str(HERE.parent/'redirection/check.py'))
R, I = lib["Range"], lib["I"]


def rng(a, b):
    return R(F(a), F(b))


def root(t):
    n = isqrt((10**44*t.numerator)//t.denominator)
    return R(F(n, 10**22), F(n+1, 10**22))


T = root(F(5))
alpha = (T-1)/2
s0 = 2+T
L, H = F("4.1"), F("4.312")
TRIM = rng(".2351", ".2366")
G = rng(".6176", ".6183")
K = (1+G).sq()

# Boxes for the single-pair windows, in the coordinates of the proof.
GUARD = [rng("-.14", ".37"), rng("-.975", "-.40"), rng("-.09", ".51"), rng("-.19", ".51")]
PAD = F(1, 2000)


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a+b
    return a


def p(n):
    return F(fib(n), fib(n+1))


def q(m, k):
    if k == -1:
        return p(m)
    return F(fib(m+k+1)+fib(m)*fib(k+1), fib(m+k+2)+fib(m+1)*fib(k+1))


def dat(n, j):
    if j == 0:
        return [(p(n), p(n-1))]*2
    if j == 1:
        return [(p(n), p(n-2)), (p(n), p(n-1))]
    m, k = n-j, j-2
    return [(q(m, k), q(m, k-1)), (q(m-1, k+1), q(m-1, k))]


def theta(g):
    # Q_{m+1}^2 (-1)^{m+1} (s0 - R_m) for g=F_{m+1}/F_{m+2}.
    # Compute differences from the common endpoint p(m+1).
    return 2*alpha/(1+alpha*g) + alpha/(1+alpha*(1-g)) - (1+alpha)/(1+(1+alpha)*g)


def center(n, j):
    if j == 0:
        return s0
    m = n-j
    return s0-(-1)**(m+1)*theta(I(p(m+1)))/fib(m+2)**2


@lru_cache(None)
def exact(a, b, i, j):
    u = F(i, a.denominator**2)
    v = F(j, b.denominator**2)
    h = (3+a+b)**2 if i == j else (b-a)**2
    assert h > 0
    return h+2*(u+v)+(u-v)**2/h


def arms(N):
    f = sorted(F(p, q) for q in range(1, N+1) for p in range(q+1) if gcd(p, q) == 1)
    out = []
    for k, (a, b) in enumerate(zip(f, f[1:])):
        # Any older endpoint farther than 1/(3q^2) cannot reach this cell.
        ls = [x for x in f[:k+1] if (a-x)*x.denominator**2 < F(1, 3)]
        rs = [x for x in f[k+1:] if (x-b)*x.denominator**2 < F(1, 3)]
        t = max(exact(x, y, 1, -1) for x in ls for y in rs)
        if t <= H**2:
            out.append(((a, b), ls, rs, t))
    return len(f)-1, out


def initial():
    N = fib(9)
    num, v = arms(N)
    events = {L**2: [[], []], H**2: [[], []]}
    count = 0
    for (x, a, b, t), (y, c, d, s) in combinations_with_replacement(v, 2):
        l = max(L**2, t, s, max(exact(z, w, 1, 1) for z in a for w in c))
        h = min(H**2, min(exact(z, w, -1, -1) for z in b for w in d))
        if l <= h:
            events.setdefault(l, [[], []])[0].append((x, y))
            events.setdefault(h, [[], []])[1].append((x, y))
            count += 1

    active = set()
    intervals = {}
    old = None
    for u, (add, remove) in sorted(events.items()):
        if old is not None:
            assert active
            if len(active) == 1:
                box, = active
                if box in intervals:
                    assert at_left == 1 and intervals[box][1] == old
                    intervals[box] = (intervals[box][0], u)
                else:
                    assert at_left > 1
                    intervals[box] = old, u
        assert active.isdisjoint(add)
        active.update(add)
        assert active
        # Singleton events must be interior to a singleton segment.
        at_left = len(active)
        if at_left == 1:
            assert not add and not remove and old is not None
        assert set(remove) <= active
        active.difference_update(remove)
        old = u
    assert not active and len(intervals) == 5

    details = []
    for j in range(5):
        cell = tuple(sorted(tuple(sorted(x)) for x in dat(8, j)))
        l, h = intervals[cell]
        z = R(root(l).lo, root(h).hi)
        assert z.inside("4.23", "4.25")
        offset = s0 if j < 2 else center(8, j)
        w = (z-offset)*(N**2*(1 if j < 2 else -1))
        g = GUARD[min(j, 3)]
        assert w.inside(g.lo, g.hi)
        assert (center(8, j)+rng(-PAD, PAD)/N**2).inside(root(l).hi, root(h).lo)
        if j == 0:
            assert (s0+rng("-.1", ".24")/N**2).inside(root(l).hi, root(h).lo)
        details.append([str(l), str(h)])
    return dict(order=N, cells=num, feasible=len(v), pairs=count, singleton_squares=details)



def arm(x, y, pos, offset):
    # x,y are denominators of reference and far endpoints, divided by Q_n.
    # The untrimmed oriented coordinates are -offset and -offset+pos/(xy).
    assert y.hi < x.lo and x.hi <= 1
    assert (x+y).lo > 1 and (x+y).hi <= (1+G).lo+F(".002")
    assert (x+2*y).lo > (1+G).hi
    assert (x/y).hi < 3
    a = -offset
    m, b = a+pos/(x*(x+y)), a+pos/(x*y)

    def trim(f, g, i, j):
        if pos < 0:
            f, g, i, j = g, f, j, i
        l, h = f+TRIM/i.sq(), g-TRIM/j.sq()
        assert l.hi < h.lo
        return l, h
    return trim(a, m, x, x+y), trim(m, b, x+y, y)


def merge(x, y):
    return {(i, j): (a+c, b+d)
            for i, (a, b) in enumerate(x) for j, (c, d) in enumerate(y)}


def first_two():
    # At x=1,y=g, x+y is exactly 1+g.
    one = I(1)
    a = alpha/(1+alpha*G)
    x = arm(one, G, 1, a)
    v = merge(x, x)
    root_l, root_h = GUARD[0].lo, GUARD[0].hi
    (a0, b0), (a1, b1), (a2, b2) = v[0, 0], v[1, 0], v[1, 1]
    assert a0.hi < root_l and b1.lo > root_h and a2.lo > root_h
    assert a1.hi < b0.lo
    assert a1.inside(".045", ".053") and b0.inside(".156", ".166")
    assert (-K*R(root_l, a1.hi)).inside(GUARD[0].lo, GUARD[0].hi)
    assert (-K*R(b0.lo, root_h)).inside(GUARD[1].lo, GUARD[1].hi)

    y = arm(one, 1-G, -1, a)
    v = merge(y, x)
    l, h = GUARD[1].lo, GUARD[1].hi
    (c, d), (e, f), (a0, b0), (a1, b1) = [v[t] for t in [(0, 1), (1, 1), (0, 0), (1, 0)]]
    assert a0.hi < l and e.hi < l and c.hi < f.lo < b0.lo
    assert f.hi < b0.lo and b1.hi < b0.lo and h < d.lo
    assert b0.inside("-.61", "-.596")
    z = theta(G)
    assert z.inside(".584", ".587")
    assert (K*(R(b0.lo, h)+z)).inside(GUARD[2].lo, GUARD[2].hi)

    # Radius PAD at the current level around the named centers.
    assert (-z+rng(-PAD, PAD)).inside(b0.hi, h)
    assert (z/K+rng(-PAD, PAD)).inside(F(".166"), root_h)
    assert (-z/(K*K)+rng(-PAD, PAD)).inside(root_l, F(".045"))
    assert (z/(K*K*K)+rng(-PAD, PAD)).inside(root_l, F(".045"))


def mixed(u, v, kind):
    # Form ratios by first treating u separately from v. Re-evaluate
    # at the four corners to avoid the dependency of numerator and denominator.
    def ratios(a, b):
        d = 2+b+a*(1+b)
        return ((2+b+a)/d, (1+b+a*b)/d,
                (1+b+2*a+a*b)/d, (1+a+a*b)/d)

    values = [ratios(a, b) for a in (u.lo, u.hi) for b in (v.lo, v.hi)]
    x, y, z, w = (R(min(q), max(q)) for q in zip(*values))
    # Here x+y and z+w are strictly smaller than 1+g.
    assert (x+y).hi < (1+G).lo and (z+w).hi < (1+G).lo

    def side(x, y):
        return arm(x, y, 1, alpha/(x*(x+alpha*y)))

    a, b = side(x, y), side(z, w)
    t = merge(a, b)
    l, h = GUARD[kind].lo, GUARD[kind].hi
    (a0, b0), (a1, b1), (a2, b2), (a3, b3) = [t[i] for i in ((0, 0), (0, 1), (1, 0), (1, 1))]
    assert a0.hi < l and h < min(b1.lo, b2.lo)
    assert max(a1.hi, a2.hi) < b0.lo and h < a3.lo
    lo, hi = min(a1.lo, a2.lo), min(a1.hi, a2.hi)
    assert F(".01") < lo and hi < F(".072")
    assert (-K*R(l, hi)).inside(GUARD[3].lo, GUARD[3].hi)
    return lo, hi



def cover(m):
    a, b = sorted((p(7), p(8)))
    return [I(p(i)) for i in range(m, 7)]+[R(a, b)]


def check():
    assert p(8) == F(21, 34) and p(9) == F(34, 55)
    assert G.lo < p(8) < p(9) < G.hi
    assert F(3, 5) <= p(5) <= F(5, 8) and p(4) == F(3, 5)
    assert (1/I(34)).sq().hi < F(".001")
    r, s = F("4.23"), F("4.25")
    assert 2/(s+root(s*s+F(4, 13**2)).hi) > TRIM.lo
    assert 2/(r+root(r*r-F(4, 13**2)).lo) < TRIM.hi
    assert TRIM.hi < F(1, 4)
    first_two()
    assert (theta(rng(".6", ".625"))).inside(".55", ".62")
    for n in range(8, 16):
        for j in range(n-3):
            for a, b in dat(n, j):
                assert max(a.denominator, b.denominator) <= fib(n+1)
                assert abs(a.numerator*b.denominator-b.numerator*a.denominator) == 1
    limits = [mixed(u, v, 2 if v.lo == 0 else 3)
              for u, v in product(cover(4), cover(0))]
    assert len(limits) == 32
    assert min(x[0] for x in limits) > F(".047")
    assert max(x[1] for x in limits) < F(".065")
    return dict(first=initial(), ratio_boxes=len(limits),
                inner_threshold=["0.047", "0.065"], radius=str(PAD))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(), indent=2))
