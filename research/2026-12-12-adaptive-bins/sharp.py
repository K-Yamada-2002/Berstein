"""Certify the sharp background maximum and the exact marked guard."""
from fractions import Fraction as F
from functools import lru_cache

RADIUS = 12
DIGITS = "123"
TAIL = F(1, 4), F(4, 5)
U, V = "1111131213", "1213111113"
SQUARE = F(36 * 646, 35**2)


@lru_cache(None)
def cylinder(w):
    x, y = TAIL
    for d in reversed(w):
        x, y = 1/(int(d)+y), 1/(int(d)+x)
    return x, y


def equation(period):
    a, b, c, d = 1, 0, 0, 1
    for k in map(int, period):
        a, b, c, d = b, a+k*b, d, c+k*d
    return c, d-a, -b


def check(bans, pairs):
    banned = set(bans.split(","))
    assert banned == {w[::-1] for w in banned}
    assert max(map(len, banned)) <= len(U) == len(V) == 10
    assert all(TAIL[0] <= 1/(d+x) <= TAIL[1] for x in TAIL for d in (1, 2, 3))
    assert cylinder("1")[0] > cylinder("2")[1] and cylinder("2")[0] > cylinder("3")[1]
    assert (2+2*TAIL[1])**2 < SQUARE
    assert F("4.357119437876171801")**2 < SQUARE < F("4.357119437876171802")**2

    def legal(w):
        return all(b not in w for b in banned)

    # With the last 3 of V marked, the left and right tails are U and V.
    assert V[-1] == "3" and V[:-1][::-1]+"3" == U
    assert legal(V*2) and legal(U*2)
    for p in (U, V):
        for i, digit in enumerate(p):
            order = DIGITS if i % 2 == 0 else DIGITS[::-1]
            assert next(d for d in order if legal(p+p[:i]+d)) == digit
    (a, b, c), (d, e, f) = equation(U), equation(V)
    assert a == d == 140 and c < 0 and f < 0 and b+e == 6*a
    assert b*b-4*a*c == e*e-4*d*f == 372096
    assert F(372096, a*a) == SQUARE

    def residual(known, j):
        if known.get(j, "3") != "3":
            return [], 0

        def possible(w, start):
            if any(known.get(i, digit) != digit for i, digit in enumerate(w, start)):
                return False
            if known and start <= 0 < start+len(w):
                return legal(w[:-start]) and legal(w[1-start:])
            return legal(w)

        todo, left_over, visits = [("", "")], [], 0
        while todo:
            p, q = todo.pop()
            visits += 1
            if (3+cylinder(p)[1]+cylinder(q)[1])**2 < SQUARE:
                continue
            if len(p) == len(q) == RADIUS:
                left_over.append((p, q))
            elif len(p) <= len(q):
                k = j-len(p)-1
                for z in known.get(k, DIGITS):
                    if possible(z+p[::-1]+"3"+q, k):
                        todo.append((p+z, q))
            else:
                k = j+len(q)+1
                for z in known.get(k, DIGITS):
                    if possible(p[::-1]+"3"+q+z, j-len(p)):
                        todo.append((p, q+z))
        return left_over, visits

    remains, bulk = residual({}, 0)
    u, v = (U*2)[:RADIUS], (V*2)[:RADIUS]
    assert sorted(remains) == sorted([(u, v), (v, u)])
    near = 0
    for pair in pairs:
        l, r = pair.split("/")
        for arm in (l, r):
            # A far inward comparison must differ before encountering the mark.
            assert legal(arm) and 0 < len(arm) <= 10
            assert all(arm[::-1] not in p*2 for p in (U, V))
        known = {0: "3", **{-i: z for i, z in enumerate(l, 1)},
                 **{i: z for i, z in enumerate(r, 1)}}
        for j in range(-RADIUS, RADIUS+1):
            if j:
                remaining, visits = residual(known, j)
                assert not remaining, (pair, j, remaining)
                near += visits
    return dict(radius=RADIUS, residual_bulk=sorted(remains), bulk_visits=bulk,
                near_visits=near, near_positions=len(pairs)*2*RADIUS,
                residual_near=0, periods=[U, V], equations=[[a,b,c], [d,e,f]])
