"""Exact lower bounds and local upper certificates for two-digit entry pairs."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-15-bridge"))
import corner

G = corner.RIDGE
L, U = "4.343461952988399153", "4.343891464532065090"
A, B, C, D, E = "11/11", "11/22", "11/21", "12/31", "23/12"
FIRST = ["11/12", "11/13", "13/22", "13/23"]


def arms(name):
    x, y = name.split("/")
    return "12211" + x, "11132" + y


# All coordinates below are integers in units of 10^-30. A pair of
# integers encloses one real number unless explicitly called a hull.
S = 10**30
WORDS = ["".join(t) for t in product("123", repeat=2)]
PAIRS = [x+"/"+y for x, y in product(WORDS, repeat=2) if
         all(corner.legal(w, G) for w in arms(x+"/"+y))]


def scaled(t):
    q = Q(t)*S
    assert q.denominator == 1
    return q.numerator


def point(t):
    return scaled(t), scaled(t)


def half(x):
    return x[0]//2, (x[1]+1)//2


def show(x):
    return [f"{a//S}.{a%S:030d}" for a in x]


@cache
def successors(suffix):
    return tuple(d for d in "123" if corner.legal(suffix+d, G))


@cache
def tail(suffix, ascending):
    out = ""
    for i in range(48):
        digits = successors(suffix)
        d = digits[0 if ascending else -1]
        out += d
        suffix = (suffix+d)[-9:]
        ascending = not ascending
    return out


@cache
def edge(w, high):
    # In odd position of the prefix, appending 1 minimizes the value
    # when it is legal. At each next digit the ordering reverses.
    a, b, c, d = 1, 0, 0, 1
    for k in map(int, w + tail(w[-9:], len(w) % 2 != high)):
        a, b, c, d = b, a+k*b, d, c+k*d
    def value(p, q):
        return (a*p+b*q)*S//(c*p+d*q)
    x, y = value(1, 4), value(4, 5)
    return min(x, y), max(x, y)+1


def extreme(pair, high):
    return corner.add(point(3), corner.add(*(edge(w, high) for w in pair)))


@cache
def hull(w):
    return edge(w, False)[0], edge(w, True)[1]


def split(pair, cap):
    u, v = pair
    a, b = hull(u)
    c, d = hull(v)
    left = len(v) >= cap or (len(u) < cap and b-a >= d-c)
    w = u if left else v
    assert len(w) < cap
    return [(u+z, v) if left else (u, v+z) for z in successors(w[-9:])]


def gap(name, proxy):
    """Partition the entire branch into cylinders strictly on one side."""
    t = scaled(proxy)
    todo = [arms(name)]
    left, right = [], []
    while todo:
        pair = todo.pop()
        if extreme(pair, True)[1] < t:
            left.append(pair)
        elif extreme(pair, False)[0] > t:
            right.append(pair)
        else:
            todo.extend(split(pair, 45))
    p = max(left, key=lambda w: extreme(w, True)[0])
    q = min(right, key=lambda w: extreme(w, False)[1])
    a, b = extreme(p, True), extreme(q, False)
    assert all(extreme(w, True)[1] < a[0] for w in left if w != p)
    assert all(extreme(w, False)[0] > b[1] for w in right if w != q)
    return dict(branch=name, cylinders=[len(left), len(right)], maximum=p, minimum=q,
                left=show(a), right=show(b)), a, b


def intersects(name, lo, hi, inner=False):
    # For exclusions keep even uncertain leaves. For witnesses require
    # a whole nonempty cylinder inside the requested closed interval.
    todo = [arms(name)]
    cap = 40 if inner else 24
    while todo:
        u, v = todo.pop()
        a, b = hull(u)
        c, d = hull(v)
        x, y = 3*S+a+c, 3*S+b+d
        if y < lo or x > hi:
            continue
        if lo <= x and y <= hi:
            return True
        if min(len(u), len(v)) == cap:
            if not inner:
                return True
        else:
            todo.extend(split((u, v), cap))
    return False


def mesh(name, start, stop, radius):
    # A single witness near the middle pays for all of [s,t].
    lo = start
    count = 0
    while lo < stop:
        hi = min(stop, lo+radius//2)
        assert lo-radius > scaled(L)
        assert intersects(name, hi-radius, lo+radius, True), (name, show((lo, hi)))
        count += 1
        lo = hi
    return count


def controls(targets, radius):
    # "excluded" removes only a branch tied at the exact threshold
    # (or farther). The lower bound assumes a strictly smaller error.
    assert all(a[1] < b[0] for (a, _), (b, _) in zip(targets, targets[1:]))
    return [set(p for p in PAIRS if p not in excluded and
                intersects(p, t[0]-radius[1], t[1]+radius[1]))
            for t, excluded in targets]


def menus(sets):
    # A feasible menu contains at least one partial choice at each step.
    choices = {frozenset()}
    for s in sets:
        choices = {m | {p} for m in choices for p in (m & s or s) if len(m | {p}) <= 4}
    return choices


def runs(sets):
    # All runs ending at the same label have the same extension costs.
    costs = {None: 0}
    for s in sets:
        costs = {x: min(n+(x != y) for y, n in costs.items()) for x in s}
    return min(costs.values())


def lower_bounds(errors, m, m4, m5):
    l, u = point(L), point(U)
    coarse = [
        [(l, []), (u, [A])],
        [(l, []), (m, [A, C]), (u, [])],
        [(l, [A]), (point("4.3436"), []), (m, []), (u, [])],
    ]
    report = []
    for k, targets in enumerate(coarse, 1):
        sets = controls(targets, errors[k-1])
        assert all(sets) and all(not x & y for x, y in combinations(sets, 2))
        report.append([sorted(s) for s in sets])

    expected = {frozenset((x, A, B, C)) for x in FIRST}
    for k in (4, 5):
        targets = [(point("4.343462880642209"), []), (point("4.34367"), []),
                   (point("4.343690085488828"), []), (m5, [D] if k == 5 else []),
                   (point("4.343711866969697"), []), (point("4.34378"), []),
                   (point("4.343818"), []), (m4, [C]), (point("4.34389"), [])]
        sets = controls(targets, errors[k-1])
        assert runs(sets) == k+1
        assert menus(sets) == expected
        for x in FIRST:
            choices = [s & {x, A, B, C} for s in sets]
            schedules = {tuple(p for i, p in enumerate(seq) if not i or p != seq[i-1])
                         for seq in product(*choices)}
            assert {s for s in schedules if len(s) <= 6} == {(x, A, B, C, B, C)}
        report.append([sorted(s) for s in sets])
    return report


def forced_cores():
    # For each minimal menu the two ends of each listed stretch
    # admit only its assigned label, even with radius 10^-16.
    starts = ["4.343485428562", "4.34347668", "4.34350056", "4.34347313"]
    common = [
        [L, "4.3434708060977385"],
        [max(starts), "4.3437003"],
        ["4.34370705", "4.34374069"],
        ["4.343771444789", "4.343794414980018"],
        ["4.343829021508432", "4.343829049355212"],
        ["4.34383776", U],
    ]
    for x, start in zip(FIRST, starts, strict=True):
        ranges = [common[0], [start, common[1][1]], *common[2:]]
        labels = [x, A, B, C, B, C]
        targets = [(point(t), []) for pair in ranges for t in pair]
        sets = controls(targets, point("1e-16"))
        assert [s & set(labels) for s in sets] == [{y} for y in labels for _ in range(2)]
    return dict(starts_A=starts, common=common)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert len(PAIRS) == 81 and len(G) == 17 and max(map(len, G)) == 10
    assert corner.ROOT == ("12211", "11132")
    assert all(b[::-1] in G for b in G)
    # Check prolongability on all proper-prefix contexts, not only
    # the contexts sampled by the two searches.
    assert all(successors(b[:j]) for b in G for j in range(len(b)))
    assert all(corner.J[0] <= 1/(d+x) <= corner.J[1]
               for d, x in product((1, 2, 3), corner.J))
    assert corner.cf("1")[0] > corner.cf("2")[1] and corner.cf("2")[0] > corner.cf("3")[1]

    a, b = extreme(arms(A), False), extreme(arms(A), True)
    c = extreme(arms(C), False)
    m = half(corner.add(b, c))
    g4, p, q = gap(C, "4.34382903543")
    g5, r, s = gap(D, "4.34371126470951")
    errors = [corner.sub(point(U), b), half(corner.sub(c, b)), corner.sub(a, point(L)),
              half(corner.sub(q, p)), half(corner.sub(s, r))]
    assert all(x[0] > y[1] for x, y in zip(errors, errors[1:]))
    assert errors[4][0] > scaled("1e-13")
    supports = lower_bounds(errors, m, half(corner.add(p, q)), half(corner.add(r, s)))

    # For 1-3 pieces bridge the ends of the A and C projections.
    assert scaled(L) < a[0] <= a[1] < scaled("4.3434721")
    assert scaled("4.3434721") - a[0] < errors[2][0]
    assert scaled("4.34370564") < b[0] <= b[1] < c[0]
    assert b[1] - scaled("4.34370564") < errors[2][0]
    assert c[1] < scaled("4.343757")
    assert scaled("4.343757") + scaled("1e-16") - c[0] < 2*errors[1][0]

    for g, left, right, lo, hi, radius in [
        (g4, p, q, "4.343815", "4.343833", errors[3][0]),
        (g5, r, s, "4.343711264099", "4.343711265", errors[4][0]),
    ]:
        assert scaled(lo) < left[0] < right[0] < scaled(hi)
        g["mesh"] = [mesh(g["branch"], scaled(lo), left[1], radius),
                     mesh(g["branch"], right[0], scaled(hi), radius)]
    print(json.dumps(dict(errors=list(map(show, errors)), a=show(a), b=show(b), c=show(c),
                          gaps=[g4, g5], first=FIRST, cores=forced_cores(), supports=supports), indent=2))


if __name__ == "__main__":
    main()
