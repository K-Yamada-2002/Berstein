"""Projective return words. Every covering inequality uses rational arithmetic."""
from fractions import Fraction as Q
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
old = runpy.run_path(str(HERE.parent / "2026-12-13-reachable-covers" / "blocks.py"))
matrix, legal, pull, J = (old[k] for k in ("matrix", "legal", "pull", "N"))
A = "1112"
U = 2**48
ANCHOR = 109107459634931, 109107459634936
FINAL = tuple(Q(U-i, 2*U-i) for i in reversed(ANCHOR))
CONE = Q(379, 1000), Q(381, 1000)
EPS = Q(1, 10**30)
RADII = {11: Q(9, 10**33), 14: Q(1, 10**112)}


def matched(u, v, start=False):
    assert set(u+v) <= set("123") and len(u) % 2 == len(v) % 2 == 0
    assert legal("11"+u) and legal(("11" if start else "12")+v)
    assert u.endswith("2111") and v.endswith(A)
    assert pull(matrix(u), J, matrix(v)) == J
    return matrix(v)


def first_steps():
    assert matrix("11") == (1, 1, 1, 2)
    assert pull(matrix("11"), (0, 5, 5, -6), matrix("11")) == J
    assert old["mul"](J, (-2, -4, 1, 2)) == (-5, -10, -10, -20)
    # Every selected pair ends in these contexts. After "12" the
    # right arm accepts all tails allowed after "11".
    prefixes = {w[:j] for w in old["BANS"] for j in range(len(w))}

    def context(word):
        return max((w for w in prefixes if word.endswith(w)), key=len)

    assert context("2111") == context("11") == "1"
    assert context("1112") == context("12") == ""
    assert matched("2111", A) == matrix(A)
    assert matrix("1122") == (3, 7, 5, 12)
    assert pull(matrix("2211"), J, matrix("1122")) == J
    # A left inverse for three of the six possible top-right coordinates.
    rows = []
    for w in ("1112", "1132", "2111", "1122", "2211", "2311"):
        p, q, r, s = matched(w[::-1]+"2111", w+A, True)
        rows.append((2*q*s, s*s, -q*q))
        assert (s+q)**2 <= 65025
        err = (1+Q(q, s))/66
        assert Q(35, 100) < Q(r, s)-err < Q(r, s)+err < Q(41, 100)
    inverse = [
        (Q(-6865, 1555848), Q(892, 583443), Q(-7709, 4667544)),
        (Q(391, 194481), Q(-425, 583443), Q(575, 583443)),
        (Q(-14507, 1555848), Q(7031, 2333772), Q(-12877, 4667544)),
    ]
    for j, vec in enumerate(inverse):
        assert sum(map(abs, vec)) < Q(1, 66)
        for i in range(3):
            assert sum(vec[h]*rows[h][i] for h in range(3)) == int(i == j)
    assert Q(2, 66**2) < Q(1, 2000)
    assert J == (4, 3, 3, -4)
    p, q, r, s = matched("2111", A, True)
    assert (p, q, r, s) == (2, 5, 3, 8)
    # Physical displacement starts at r=1/2, b=-4e, d=0.
    assert CONE[0] <= Q(2*r+p, 2*s+q) <= CONE[1]
    assert (2*s+q)**2 == 441
    for (a, b), err, small, large in [
        ((Q(35, 100), Q(41, 100)), Q(1, 2000), 90, 110),
        (CONE, Q(1, 10**7), 97, 99),
    ]:
        assert small < (s+q*a)**2-q*q*err <= (s+q*b)**2+q*q*err < large
        assert CONE[0] < (r+p*a)/(s+q*a)-err/small
        assert (r+p*b)/(s+q*b)+err/small < CONE[1]
        assert err/small**2 <= Q(1, 10**7)
    assert 65025*110 < 10**7


def angles(n):
    if n == 0:
        return CONE
    p, q, r, s = matrix(A*n)
    return Q(r, s)-Q(1, 10**24), Q(p+r, q+s)+Q(1, 10**24)


def layer(lines, interval, after):
    marker, code, size = next(lines).split()
    assert marker == "stage"
    n = int(code)
    lo, hi = angles(n)
    err = EPS if n else Q(1, 10**7)
    arcs = []
    for _ in range(int(size)):
        u, v = next(lines).split()
        p, q, r, s = matched(u, v)
        assert p*s-q*r == 1 and 0 < q < s and 0 < lo < hi < 1
        small, large = (s+q*lo)**2-q*q*err, (s+q*hi)**2+q*q*err
        assert small > 1 and err/small**2 <= EPS
        assert after[0] <= Q(r, s)-err/small
        assert Q(r+p, s+q)+err/small <= after[1]
        a, b = interval[0]/small, interval[1]/large
        assert 0 < a < b
        arcs.append((a, b))
    start, end = min(arcs)
    for a, b in sorted(arcs):
        assert a <= end
        end = max(b, end)
    return (start, end), n, len(arcs)


def cover(padding):
    lines = iter((HERE/"routes.txt").read_text().splitlines())
    out = []
    for k, radius in RADII.items():
        assert (Q(1, 2*10**k+1)+2*EPS)/(1-2*EPS) <= Q(1, 2*10**k)
        assert Q(21, 5)-2*radius > Q("4.19761")
        tag, name, l, h = next(lines).split()
        assert tag == "target" and int(name) == k
        window = int(l), int(h)
        assert 0 < window[0] < window[1] <= U//1000
        after = FINAL
        # |b|/(2-p)^2 = |b|(1-r)^2.
        interval = (Q(int(l), U)/(1-after[1])**2/(1-padding),
                    Q(int(h), U)/(1-after[0])**2/(1+padding))
        stages = []
        while True:
            interval, n, count = layer(lines, interval, after)
            stages.append(dict(angular_code=n, pairs=count,
                               low=str(interval[0]), high=str(interval[1])))
            after = angles(n)
            if n == 0:
                break
        a, b = interval
        assert 99*a < b and 441*radius <= b
        assert a > {11: Q(4, 10**32), 14: Q(7, 10**112)}[k]
        # General projective initial mass, including all three directions.
        assert 10**7 * radius / 10**5 <= b
        out.append(dict(exponent=k, radius=str(radius), window=window, layers=stages))
    assert next(lines, None) is None
    return out


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    first_steps()
    r, s = FINAL
    assert Q("0.37") < r < s < Q("0.39") and s-r < Q(1, 10**14)
    assert 5*r*r+6*r-3 < 0 < 5*s*s+6*s-3
    # Leave room for any number of extra simple pairs at the end.
    padding = Q(1, 10**12)
    assert 1-padding < ((1-Q(3, 10**14))/(1+Q(2, 10**14)))**2
    assert ((1+Q(3, 10**14))/(1-Q(2, 10**14)))**2 < 1+padding
    cover(padding)
    return cover(Q(0))


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
