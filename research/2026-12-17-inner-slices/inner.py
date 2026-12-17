"""Directed rational checks for two interior cells of the 17-word system."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
import json
from math import isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-16-periodic-edges"))
from edges import BANS, CONTEXTS, choices, ctx, legal, matrix

A = "1221111", "1113211"
PAIR = "122111112212122131111", "1113211232132112111111"
P = Q(509, 500)
J = Q(1, 4), Q(4, 5)
I = Q("4.34350056"), Q("4.3437003")
CUT = Q(".567833226"), Q(".567833235")
S = 10**50
G = tuple(Q(isqrt(5*S*S)-S+i, 2*S) for i in (0, 1))
BOX = tuple((Q(x)-Q("1e-10"), Q(x)+Q("1e-10"))
            for x in (".6092959752", ".61723048584", ".15108260146"))


def enclosed(x, y):
    return y[0] < x[0] <= x[1] < y[1]


def show(x, n=16):
    def fmt(k):
        return f"{k//10**n}.{k%10**n:0{n}d}"
    assert x[0] >= 0
    return [fmt(x[0]*10**n//1), fmt(-(-x[1]*10**n//1))]


def corners(f, *args):
    values = [f(*p) for p in product(*args)]
    return min(values), max(values)


def plus(x, y):
    return x[0]+y[0], x[1]+y[1]


def mul(x, y):
    return corners(lambda a, b: a*b, x, y)


def cf(w, x):
    a, b, c, d = matrix(w)
    return corners(lambda t: (a*t+b)/(c*t+d), x)


@cache
def end(s, small):
    word = ""
    for _ in range(80):
        digit = choices(s, small)[0]
        word += digit
        s, small = ctx(s+digit), not small
    return cf(word, J)


W, Z = end("111", True), end("111", False)


def physical():
    # F_w(t) has derivative of magnitude 1/(ct+d)^2.
    shapes, den = [], []
    base = (Q(3), Q(3))
    for i, (root, w, z) in enumerate(zip(A, PAIR, (Z, W))):
        assert w.startswith(root) and legal(w) and ctx(w) == "111"
        assert len(w) % 2 == 1-i
        _, _, c, d = matrix(w)
        shapes.append((Q(c, d),)*2)
        assert enclosed(cf(w[::-1], (Q(0), Q(1))), BOX[i])
        den.append(tuple(c*x+d for x in z))
        base = plus(base, cf(w, z))
    t = corners(lambda a, b: (a/b)**2, *den)
    scale = corners(lambda a: 1/a**2, den[0])
    params = (*shapes, t)
    assert all(enclosed(x, b) for x, b in zip(params, BOX))
    return params, base, scale


def shift(r, x, z, sign=1):
    # Increasing in x, decreasing in z and r before applying the sign.
    return corners(lambda a, b, c: sign*(b-c)*(1+a*c)/(1+a*b), r, x, z)


class Chart:
    def __init__(self, params):
        self.r, self.s, self.t = params
        self.width = self.value(W, Z)

    def value(self, x, y):
        return plus(shift(self.r, x, Z, -1), mul(self.t, shift(self.s, y, W)))

    def atom(self, band, j):
        pos = corners(lambda x, h: 64*x/h, band, self.width)
        assert enclosed(pos, (j, j+1))
        return show(pos, 9)

    @cache
    def side(self, i, w):
        # The original orientation is reversed on the left only.
        assert legal("111"+w)
        s = ctx("111"+w)
        low = (len(w)+1-i) % 2 == 0
        points = [cf(w, end(s, small)) for small in (low, not low)]
        if i:
            return [mul(self.t, shift(self.s, x, W)) for x in points]
        return [shift(self.r, x, Z, -1) for x in points]

    def split(self, pair, stop=None):
        widths = []
        for i, w in enumerate(pair):
            a, b = self.side(i, w)
            widths.append(-1 if stop and w == stop[i] else b[1]-a[0])
        i = int(widths[1] > widths[0])
        for d in choices(ctx("111"+pair[i]), True):
            child = list(pair)
            child[i] += d
            yield tuple(child)

    def hull(self, pair):
        return tuple(plus(x, y) for x, y in zip(self.side(0, pair[0]),
                                                 self.side(1, pair[1])))

    def gap(self):
        todo = [("", "")]
        left, right = [], []
        while todo:
            pair = todo.pop()
            lo, hi = self.hull(pair)
            if hi[1] < CUT[0]:
                left.append((hi, pair))
            elif lo[0] > CUT[1]:
                right.append((lo, pair))
            else:
                assert sum(map(len, pair)) < 50
                todo.extend(self.split(pair))
        endpoints = []
        for group, op in ((left, max), (right, min)):
            a = op(x[0] for x, _ in group)
            b = op(x[1] for x, _ in group)
            endpoints.append((a, b))
        band = endpoints[0][0], endpoints[1][1]
        return endpoints, dict(leaves=[len(left), len(right)],
                               atom50=self.atom(band, 50),
                               ends=[show(x) for x in endpoints])

    def golden(self):
        u, v = "2312"+"1"*6, "3"+"1"*8
        target = self.value(cf(u, G), cf(v, G))
        pair = ("", "")
        margins = []
        while pair != (u, v):
            keep = []
            for child in self.split(pair, (u, v)):
                if u.startswith(child[0]) and v.startswith(child[1]):
                    keep.append(child)
                else:
                    lo, hi = self.hull(child)
                    margins.append(max(target[0]-hi[1], lo[0]-target[1]))
            pair, = keep
        assert min(margins) > Q("1e-10")
        deriv = []
        for w, r, z in ((u, self.r, Z), (v, self.s, W)):
            assert ctx("111"+w) == "111" and len(w) % 2 == (w == v)
            a, b, c, d = matrix(w)
            h = corners(lambda x: (c+x*a)/(d+x*b), r)
            assert max(abs(x-y) for x, y in product(h, G)) < Q(".005")
            deriv.append(corners(lambda x, y, g: ((1+x*y)/(c*g+d+x*(a*g+b)))**2,
                                 r, z, G))
        ratio = corners(lambda t, a, b: t*b/a, self.t, *deriv)
        assert enclosed(ratio, (Q("1.14"), Q("1.15")))
        assert deriv[0][0]*Q(".005") > Q("1e-10")
        return target, ratio, dict(atom36=self.atom(target, 36), normalized=show(target),
                                   rejected=len(margins), margin=show((min(margins),)*2),
                                   left_derivative=show(deriv[0]), q=show(ratio))


def phases(q):
    # After u,v let d count extra ones on the right minus those on the left.
    # Both shapes tend to g. Convert the derivative at g back to the low anchor.
    assert q[1]*G[1]**8*(1+G[1]*Z[1])**2 < P**-155
    assert q[0]*G[1]**-8/(1+G[1]*Z[1])**2 > P**155
    rows = []
    for d, p in product(range(-3, 4), (0, 1)):
        h = (p+d) % 2
        a, b = (W, Z)[p], (W, Z)[h]
        t = corners(lambda r, g, x, y: r*g**(2*d)*((1+g*x)/(1+g*y))**2,
                    q, G, a, b)
        if t[1] < P**-155 or t[0] > P**155:
            continue
        k, = [j for j in range(-155, 155) if P**j < t[0] <= t[1] < P**(j+1)]
        i, = [j for j in range(16)
              if P**(16*k+j) < t[0]**16 <= t[1]**16 < P**(16*k+j+1)]

        def total(x, y):
            return plus(shift(G, x, a, (-1)**p), mul(t, shift(G, y, b, (-1)**h)))

        pos = corners(lambda x, w: 64*x/w, total(G, G), total((Z, W)[p], (Z, W)[h]))
        atom = pos[0]//1
        assert 0 < atom < 63 and enclosed(pos, (atom, atom+1))
        rows.append(dict(d=d, parity=[p, h], bin=k, slice=i, atom=atom, position=show(pos, 8)))
    assert len(rows) == 12
    return rows


def direct_check(rows):
    # Independent finite control. Append 40 or 41 ones to the literal left
    # prefix and 40 or 41 plus d on the right. Use the physical matrices.
    for row in rows:
        p, h = row["parity"]
        n = 41-p
        w = PAIR[0]+"2312"+"1"*(6+n)
        v = PAIR[1]+"3"+"1"*(8+n+row["d"])
        assert (len(w) % 2, len(v) % 2) == (p, h)
        assert all(legal(z) and ctx(z) == "111" for z in (w, v))
        a, b = (W, Z)[p], (W, Z)[h]
        _, _, c, d = matrix(w)
        _, _, e, f = matrix(v)
        t = corners(lambda x, y: ((c*x+d)/(e*y+f))**2, a, b)
        j = 16*row["bin"]+row["slice"]
        assert P**j < t[0]**16 <= t[1]**16 < P**(j+1)
        lo = plus(cf(w, a), cf(v, b))
        hi = plus(cf(w, (Z, W)[p]), cf(v, (Z, W)[h]))
        value = plus(cf(w, G), cf(v, G))
        pos = corners(lambda x, y, z: 64*(z-x)/(y-x), lo, hi, value)
        assert enclosed(pos, (row["atom"], row["atom"]+1))


def checks():
    assert BANS == {w[::-1] for w in BANS}
    assert len(BANS) == 17 and max(map(len, BANS)) == 10
    assert all(J[0] <= 1/(d+x) <= J[1] for d, x in product((1, 2, 3), J))
    assert all(1/(d+J[1]) > 1/(d+1+J[0]) for d in (1, 2))
    assert all(choices(s, True) for s in CONTEXTS)
    assert ctx("1111") == "111" and G[1]**2 < Q(".382")
    for d in "23":
        assert legal("111"+d)
        s = ctx("111"+d)
        x = cf(d, (end(s, True)[0], end(s, False)[1]))
        assert enclosed(shift(G, x, G, -1), (Q(".191"), Q(".415")))
    assert Q(".995")*Q(".191")-Q("1.15")*Q("1.005")*Q(".382")*Q(".415") > Q(".005")
    assert Q(".005")/Q(".382") > 2*Q(".006")
    assert 2*Q(".005")*Q(".415")**2*Q("2.15") < Q(".004")
    assert P**-1696 < BOX[2][0]**16 < BOX[2][1]**16 < P**-1695
    # Reach a constant 2 run from any past. Ten digits erase the old context.
    pads = ["".join(w) for n in range(6) for w in product("123", repeat=n)]
    lengths = [len(next(w for w in pads if legal(s+w+"2"*10))) for s in CONTEXTS]
    assert all(legal("2"*10+d*20+"2"*10+w) for d, w in zip("23", PAIR))
    return max(lengths)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    pad = checks()
    params, base, scale = physical()
    box = Chart(BOX)
    _, gap = box.gap()
    _, q, golden = box.golden()
    literal = Chart(params)
    ends, gap2 = literal.gap()
    point, _, golden2 = literal.golden()
    heights = [plus(base, mul(scale, x)) for x in ends]
    hull = base[0], plus(base, mul(scale, literal.width))[1]
    assert enclosed(hull, I)
    result = dict(pair=PAIR, pad=pad, box=dict(gap=gap, golden=golden, phases=phases(q)),
                  literal=dict(params=[show(x) for x in params], hull=show(hull, 28),
                               gap=gap2, golden=golden2,
                               gap_heights=[show(x, 31) for x in heights],
                               golden_height=show(plus(base, mul(scale, point)), 31)))
    direct_check(result["box"]["phases"])
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
