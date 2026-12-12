"""A rational test of three-coordinate successor covers after 11 / 11."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
GUARD = HERE.parent / "2026-12-13-moving-bands" / "verify.py"
BANS = ("131", "32313", "31323")
PIVOT, CENTER = Q(1, 2), Q(4, 5)
R = Q(1, 1000)
N = (4, 3, 3, -4)  # Multiply the unit determinant normalization by five.


def legal(w):
    return all(b not in w for b in BANS)


def mul(u, v):
    a, b, c, d = u
    e, f, g, h = v
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def matrix(word):
    t = 1, 0, 0, 1
    for j in word:
        t = mul(t, (0, 1, 1, int(j)))
    return t


def pull(u, m, v):
    a, b, c, d = u
    return mul(mul((a, c, b, d), m), v)


def transfer(u, v, radius):
    """Return the minimum slack, a vertex test count and a minimizer."""
    lo, hi = 1-radius, 1+radius
    minima = []
    vertices = 0
    for b, z in product((PIVOT-radius, PIVOT+radius), (CENTER-radius, CENTER+radius)):
        def cuts(t):
            # The inequalities are affine in (1,t,t^2) before dividing by t.
            m = PIVOT
            a, f, c, d = pull(u, (b+t*t*m-z*m*b, 1-z*m, t*t-z*b, -z), v)
            s = f-m*d
            return (s-t/(1+R), t/(1-R)-s,
                    a-m*c-(PIVOT-R)*s, (PIVOT+R)*s-a+m*c,
                    -d-(CENTER-R)*s, (CENTER+R)*s+d)

        for i, (e, f, g) in enumerate(zip(cuts(-1), cuts(0), cuts(1))):
            a, h = (e+g)/2-f, (g-e)/2
            args = [lo, hi]
            if a > 0 and lo < -h/(2*a) < hi:
                vertices += 1
                args.append(-h/(2*a))
            for t in args:
                val = (a*t+h)*t+f
                assert val == cuts(t)[i]
                minima.append((val, i, b, t, z))
    return min(minima), vertices


def run():
    assert R < Q(1, 10)
    assert matrix("11") == (1, 1, 1, 2)
    assert pull(matrix("11"), (0, 5, 5, -6), matrix("11")) == N
    words = {"".join(w): matrix(w) for w in product("123", repeat=4) if legal("11"+"".join(w))}
    pairs = [(u, v) for u, v in product(words, repeat=2) if pull(words[u], N, words[v]) == N]
    assert len(pairs) == 6
    assert all(legal("11"+u+v) for u, v in product([x for x, _ in pairs], repeat=2))
    assert all((v, u) in pairs for u, v in pairs)
    # Bracket the maximum common input radius on the 10^-12 grid.
    def check(k):
        return [transfer(words[u], words[v], Q(k, 10**12)) for u, v in pairs]

    lo, hi = 0, 10**9
    while hi-lo > 1:
        k = (lo+hi)//2
        if min(check(k))[0][0] > 0:
            lo = k
        else:
            hi = k
    good = check(lo)
    bad = check(hi)
    assert lo > 0 and min(good)[0][0] > 0 and min(bad)[0][0] < 0
    (value, i, b, t, z), _ = min(bad)
    j = bad.index(min(bad))
    guard = runpy.run_path(str(GUARD))
    assert guard["BANS"] == ",".join(BANS)
    return dict(noncentral=guard["guards"]()["11/11"], words=len(words),
                pairs=pairs, output_radius=str(R), input_grid=10**12,
                inside=lo, outside=hi, strict_slack=str(min(good)[0][0]),
                vertex_tests=sum(n for _, n in good), failure=dict(
                    pair=pairs[j], cut=i, b=str(b), t=str(t), z=str(z), slack=str(value)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print(json.dumps(run(), indent=2))
