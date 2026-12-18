"""Arithmetic supporting the bridge, gap and correlation arguments."""
from fractions import Fraction as Q
from itertools import product
from random import Random

from endpoint import LANGUAGE as KF
from local import alphabet_hull
from quadratic import Quad, Ternary, cf, hull, matrix, merge, sum_hull, tail_endpoint


def thickness(full):
    if full:
        m = Ternary(Q(-1, 2), Q(1, 6))
        M = 3*m
        assert 0 < m < M < 1 and m == 1/(3+M) and M == 1/(1+m)
        cap = Ternary(Q(9, 5), Q(-1, 5))
    else:
        m, M = Quad(-1, Q(2, 5)), Quad(Q(-4, 3), Q(2, 3))
        assert (m, M) == hull(KF, ())
        cap = Quad(Q(5, 8), Q(1, 16))
    branches = {1: (1/(1+M), M), 2: (1/(2+M), 1/(2+m)), 3: (m, 1/(3+m))}
    if not full:
        for state in KF.states:
            for d in KF.allowed_digits(state):
                s = KF.step(state, d)
                low = 1/(d+tail_endpoint(KF, s, False))
                high = 1/(d+tail_endpoint(KF, s, True))
                assert branches[d][0] <= low <= high <= branches[d][1]
    first, forced = {}, {}
    for k, j in ((3, 2), (2, 1), (3, 1)):
        a, b = branches[k]
        d = branches[j][0]
        assert 0 < a < b < d
        first[f"{k}/{j}"] = (b-a)/(d-b)*(1+d)/(1+a)
        for e in (1, 2, 3):
            x, y = cf((j, e), m), cf((j, e), M)
            assert b < x < y
            forced[f"{j}{e}/{k}"] = (y-x)/(x-b)
    assert max(forced.values()) < max(first.values()) == cap < 1
    return {k: v.data() for k, v in {**first, **forced, "bound": cap, "product": cap*cap}.items()}


def cylinders(word, n):
    active = [word]
    for _ in range(n):
        active = [w+(d,) for w in active for d in KF.allowed_digits(KF.scan(w))]
    return sorted(hull(KF, w) for w in active)


def exclude(u, v, n, low, high):
    """Check the nearest two boundaries in each row of the Cartesian product."""
    left, right = cylinders(u, n), cylinders(v, n)
    assert all(b < c for (_, b), (c, _) in zip(right, right[1:]))
    assert low <= high
    j = len(right)-1
    before, after = [], []
    for a, b in left:
        while j >= 0 and a+right[j][0] > high:
            j -= 1
        if j >= 0:
            before.append(b+right[j][1])
        if j+1 < len(right):
            after.append(a+right[j+1][0])
    assert max(before) < low <= high < min(after)
    return dict(counts=[len(left), len(right)], open_gap=[max(before).data(), min(after).data()])


def gaps():
    lo, hi = Quad(Q(5, 3), Q(-1, 3)), Quad(Q(-7, 6), Q(17, 30))
    assert sum_hull(KF, (3,), (3,))[1] == lo < hi == sum_hull(KF, (3,), (2,))[0]
    for a, b in product((1, 2, 3), repeat=2):
        if (a, b) != (3, 3):
            assert sum_hull(KF, (a,), (b,))[0] >= hi
    u, v = (1, 1, 2), (1, 2, 2)
    spans = [(a+c, b+d) for a, b in cylinders(u, 1) for c, d in cylinders(v, 1)]
    assert merge(spans) == [sum_hull(KF, u, v)]
    witness = Q(968640126, 10**9)
    a, b = alphabet_hull((1, 2), 2)
    c, d = alphabet_hull((3,), 3)
    assert a[1]+c[1] < witness < b[0]+d[0]
    return {"global": [lo.data(), hi.data()],
            "112/122": exclude(u, v, 2, Q(31977, 25000), Q(127921, 100000)),
            "12/3": exclude((1, 2), (3,), 9, witness, witness),
            "21/11": exclude((2, 1), (1, 1), 4, Q(9399, 10000), Q(470003, 500000))}


def cap_test():
    # All parent states here are empty or 1. Cap uses a binary *tail*.
    def cap(w):
        assert KF.scan(w) in ((), (1,))
        return alphabet_hull(w, 2)

    def width_lower(x):
        return x[1][0]-x[0][1]

    def separation(x, y):
        return max(x[0][1]-y[1][0], y[0][1]-x[1][0])

    report = {}
    for left, right, t in (("21", "11", "47/50"), ("31", "11", "419/500"),
                           ("12", "11", "63901/50000"), ("12", "12", "34921/25000")):
        u, v = tuple(map(int, left)), tuple(map(int, right))
        # At these prefixes cap(Ui) can be evaluated with a binary tail.
        capped = cap(u)
        trim = [alphabet_hull(v+(j,), 3) for j in (2, 3)]
        low = min(x[0][1] for x in trim)
        high = max(x[1][0] for x in trim)
        assert width_lower(capped) > separation(*trim) > 0
        assert high-low > separation(cap(u+(1,)), cap(u+(2,))) > 0
        assert capped[0][1]+low < Q(t) < capped[1][0]+high
        report[left+"/"+right] = exclude(u, v, 4, Q(t), Q(t))
    return report


def correlations():
    # Matrix entries of H are reconstructed from V = U H^T.
    rng = Random(20261001)
    count = 0
    for _ in range(1000):
        u, v = [tuple(rng.choice((1, 2, 3)) for _ in range(rng.randrange(12)))
                for _ in range(2)]
        a, b, c, d = matrix(u)
        e, f, g, h = matrix(v)
        det = a*d-b*c
        A, B = det*(d*e-b*g), det*(a*g-c*e)
        C, D = det*(d*f-b*h), det*(a*h-c*f)
        assert (a*A+b*B, a*C+b*D, c*A+d*B, c*C+d*D) == (e, f, g, h)
        for t in (Q(0), Q(1, 7), Q(3, 7), Q(1, 2), Q(1)):
            delta = cf(v, t)-cf(u, t)
            assert delta == det*((A-D)*t+C-B*t*t)/((c*t+d)*(g*t+h))
            assert abs(delta) <= Q(abs(A-D)+abs(C)+abs(B), d*h)
            count += 1
    return count


def finite_slice(cert):
    """Direct terminal outer-cover check. No assertion about intervening edges."""
    lo, hi = map(Q, cert["target"])
    assert (lo, hi) == (Q(1464014470797, 10**12), Q(1464014470799, 10**12))
    pairs = cert["pairs"]
    assert len(pairs) == 8 and min(len(w) for pair in pairs for w in pair) == 24
    spans = [sum_hull(KF, tuple(map(int, u)), tuple(map(int, v))) for u, v in pairs]
    assert any(a <= lo and hi <= b for a, b in merge(spans))
    return dict(pairs=len(pairs), min_digits=24, target=cert["target"], outer_only=True)
