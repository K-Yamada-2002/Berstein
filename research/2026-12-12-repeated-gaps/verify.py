"""Exact finite part of the three binary constructions. Run without -O."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
import json

DIGITS = "123"
J = Q(5, 19), Q(19, 24)
P, B = "3313", "313"
T = ("", P)
L = (B, P)
H = ("3312", "1333")
V = ("312", "1333")
R = 4
S = 10**18
# (floor(S*q), direction into the construction, first and second prefixes)
CASES = (
    (4080492608209746671, +1, "1211331", "2132121"),
    (4080623129482949795, +1, "123312121", "211113321"),
    (4080629746426410048, -1, "123312211132", "21111321321111"),
)


@cache
def matrix(w):
    a, b, c, d = 1, 0, 0, 1
    for digit in map(int, w):
        a, b, c, d = b, a+digit*b, d, c+digit*d
    return a, b, c, d


@cache
def box(w, domain=J):
    a, b, c, d = matrix(w)
    x, y = sorted((a*t+b)/(c*t+d) for t in domain)
    return x, y


def height(w, i):
    a, b = box(w[:i][::-1])
    c, d = box(w[i+1:])
    return int(w[i])+a+c, int(w[i])+b+d


def force(lo, hi, u, v):
    # Stop each branch only on exclusion or when the desired prefixes hold.
    pairs = [("", "")]
    counts = []
    hits = 0
    for k in range(1, 30):
        surviving = []
        for x, y in pairs:
            for d, e in product(DIGITS, repeat=2):
                a, b = x+d, y+e
                w = a[::-1]+"3"+b
                start, stop = height(w, k)
                top = min(hi, stop)
                if max(lo, start) > top:
                    continue
                if any(height(w, i)[0] > top for i, z in enumerate(w) if z == "3" and i != k):
                    continue
                if any(f.startswith(u+P) and g.startswith(v+P) for f, g in ((a, b), (b, a))):
                    hits += 1
                else:
                    surviving.append((a, b))
        pairs = surviving
        counts.append(len(pairs))
        if not pairs:
            assert hits > 0
            return dict(active=counts, matched=hits)
    raise AssertionError("Unresolved prefix")


def deviations():
    # Enumerate all improving first differences. After five periodic
    # digits, four more phases suffice for the context and parity.
    contexts = {d+P for d in DIGITS}
    for context in contexts:
        for block in (P, B):
            assert (context+block)[-5:] in contexts
    banned = set()
    for target, maximize, excluded in (
            (T, True, None), (L, False, None), (H, True, P), (V, False, B)):
        stem, period = target
        assert len(period) == 4
        stream = stem+period*3
        if excluded:
            assert not stream.startswith(excluded)
        for i in range(len(stem)+5+len(period)):
            for digit in DIGITS:
                improve = digit < stream[i] if maximize ^ bool(i % 2) else digit > stream[i]
                if not improve:
                    continue
                trial = stream[:i]+digit
                if excluded and trial.startswith(excluded):
                    continue
                for context in contexts:
                    banned.add((context+trial)[-6:])
    assert banned == {s+d for s in contexts | {"31213"} for d in "12"}
    lower = {}
    for word in sorted(banned):
        assert word[4] == "3"
        bound = height(word, 4)[0]
        assert bound > Q("4.081")
        lower[word] = str(bound)
    return lower


def membership(u, v):
    # Windows meeting the marked 3 and windows entirely in either arm.
    n = 2*R+1
    x, y = u+P, v+P
    assert min(len(x), len(y)) >= 2*R
    w = x[::-1]+"3"+y
    windows = {w[i:i+n] for i in range(len(x)-2*R, len(x)+1) if i != len(x)-R}
    for prefix in (x, y):
        for k in range(5):
            for blocks in product((P, B), repeat=k):
                for stem, period in (T, H, V):
                    tail = period*4+("33" if period == P else "")
                    assert tail.endswith("1333") and len(tail) >= 2*(n-1)
                    arm = prefix+"".join(blocks)+stem+tail+"2"*n
                    windows.update(arm[i:i+n] for i in range(len(arm)-n+1))
    assert all(len(z) == n for z in windows)
    top = max(height(z, R)[1] for z in windows)
    assert top < Q("4.08")
    return dict(radius=R, windows=len(windows), upper=str(top))


def end_box(target):
    pre, period = target
    return box(pre+period*12)


def q_box(u, v, left=T, right=T):
    a, b = box(u+P, end_box(left))
    c, d = box(v+P, end_box(right))
    return 3+a+c, 3+b+d


def scaled(prefix, ref, target):
    # Enclose d_W^2 * |F_prefix,W(ref)-F_prefix,W(target)| uniformly
    # for every W starting with P and ending with the palindrome B.
    _, _, c, d = matrix(prefix)
    a, b = box(P, (Q(0), Q(1)))
    f, g = box(B[::-1], (Q(0), Q(1)))
    t, s = end_box(ref)
    x, y = end_box(target)
    assert s < x or y < t
    small, large = sorted((abs(t-y), abs(s-x)))
    lower = small/((d+c*b)**2*(1+g*s)*(1+g*y))
    upper = large/((d+c*a)**2*(1+f*t)*(1+f*x))
    assert 0 < lower <= upper
    return lower, upper


def digits(x):
    scale = 10**30
    a, b = (int(t*scale) for t in x)
    assert a == b
    return f"{a//scale}.{a%scale:030d}"


def dimension():
    # Ratios in the coordinate z=x/(1+r*x). The two long comparisons
    # only use integer powers of rationals.
    r = Q(531, 2000)
    domain = Q("0.2654"), Q("0.30625")
    assert domain[0] < end_box(L)[0] < end_box(T)[1] < domain[1]
    lower, upper = Q(158, 1521), Q(83, 799)
    assert Q("0.103879") < lower < upper < Q("0.103880")
    weights = (438328, 561673)
    costs = (438326, 561671)
    assert sum(weights) > 10**6 > sum(costs)
    bounds = {}
    ratios = {}
    for w, weight, cost in zip((P, B), weights, costs):
        a, b, c, d = matrix(w)
        assert abs(a*d-b*c) == 1
        # Allow for the distortion of the sum of the two parent maps.
        x, y = domain
        ratio = ((1+x)/(1+y))**2/(c*y+d)**2
        assert ratio > Q(1, 3000)
        ratios[w] = str(ratio)
        lo, hi = sorted(((1+r*x)/(c*x+d+r*(a*x+b)))**2 for x in domain)
        assert 0 < lo <= hi < 1
        assert lo**lower.numerator > Q(weight, 10**6)**lower.denominator
        assert hi**upper.numerator < Q(cost, 10**6)**upper.denominator
        bounds[w] = [str(lo), str(hi)]
    return dict(lower=str(lower), upper=str(upper), derivative_ranges=bounds,
                child_ratio_lower=ratios)

def verify(m, sign, u, v):
    assert sign in (-1, 1) and all((-1)**len(w) == -sign for w in (u, v))
    ends = sorted([q_box(u, v), q_box(u, v, L, L)])
    lo, hi = ends[0][0], ends[1][1]
    assert Q("4.08") < lo < hi < Q("4.081")
    assert Q(m, S) < q_box(u, v)[0] <= q_box(u, v)[1] < Q(m+1, S)
    assert all((z+P)[-5:] in {d+P for d in DIGITS} for z in (u, v))
    forced = force(lo, hi, u, v)
    member = membership(u, v)
    gaps = {}
    points = [q_box(u, v)]
    for letter, ref, other in ((P, T, H), (B, L, V)):
        inside = (letter+L[0], L[1])
        a_max = sum(scaled(w, ref, inside)[1] for w in (u, v))
        b = [scaled(w, ref, other) for w in (u, v)]
        winner = min(range(2), key=lambda i: b[i][1])
        assert b[winner][1] < b[1-winner][0]
        assert b[winner][0] > 5*a_max
        close = q_box(u, v, inside, inside)
        far = q_box(u, v, *((other, ref) if winner == 0 else (ref, other)))
        gaps[letter] = dict(first_gap=sorted([digits(close), digits(far)]),
                            changed_arm=winner+1, ratio_lower_milli=int(1000*b[winner][0]/a_max))
        if letter == P:
            points.extend([close, far, q_box(u, v, T, L)])
        else:
            points.extend([far, close, q_box(u, v, L, L)])
    if sign < 0:
        points.reverse()
    assert all(a[1] < b[0] for a, b in zip(points, points[1:]))
    return dict(prefixes=[u, v], direction="right" if sign > 0 else "left",
                root=[digits(p) for p in ends], force=forced, gaps=gaps, membership=member)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert P.endswith(B) and B == B[::-1]
    for digit in DIGITS:
        assert J[0] <= box(digit)[0] < box(digit)[1] <= J[1]
    assert box("3")[1] < box("2")[0] and box("2")[1] < box("1")[0]
    assert 2+2*J[1] < Q("4.08")
    order = [L, (B+L[0], P), V, H, (P+L[0], P), T]
    assert all(end_box(a)[1] < end_box(b)[0] for a, b in zip(order, order[1:]))
    families = [verify(*c) for c in CASES]
    assert all(a["root"][1] < b["root"][0] for a, b in zip(families, families[1:]))
    print(json.dumps(dict(deviations=deviations(), dimension=dimension(), gap_families=families),
                     indent=2))
