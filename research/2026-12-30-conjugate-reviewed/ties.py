"""Integer test for a quadratic tie. No continued-fraction search bound."""
from fractions import Fraction as F
from functools import cache
from math import gcd, isqrt, lcm, prod
import json

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

LARGE = (7894751, 8438448463, 3586481, 51501515727258367)


@cache
def check_prime(p):
    assert p >= 2
    if p == LARGE[-1]:
        # Prove that 5 has order p-1.
        factors = (2, 3, 7, 11, 1627, 219749, 311791)
        assert prod(factors) == p-1 and pow(5, p-1, p) == 1
        for f in factors:
            check_prime(f)
            assert pow(5, (p-1)//f, p) != 1
    else:
        assert p < 10**11 and all(p % j for j in range(2, isqrt(p)+1))


def factors(n):
    original = n
    result = {}
    for p in (*LARGE, *range(2, 20001)):
        if p > n or n % p:
            continue
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
    if n != 1:
        result[n] = 1
    assert original == prod(p**e for p, e in result.items())
    for p in result:
        check_prime(p)
    return dict(sorted(result.items()))


def ratios(f):
    # coprime a,c > 0 such that ac divides A
    pairs = [(1, 1)]
    for p, k in f.items():
        pairs = [(a*p**max(0, e), c*p**max(0, -e))
                 for a, c in pairs for e in range(-k, k+1)]
    return [F(sign*a, c) for a, c in pairs if a != c for sign in (-1, 1)]


def data(head, cycle):
    a, b, c, d = 1, 0, 0, 1
    for digit in map(int, cycle):
        a, b, c, d = b, a+b*digit, d, c+d*digit
    D = (d-a)**2+4*b*c
    assert D > 0 and isqrt(D)**2 != D
    x, y = F(a-d, 2*c), F(1, 2*c)
    for digit in map(int, head[::-1]):
        x += digit
        n = x*x-D*y*y
        x, y = x/n, -y/n
    return x, y, D


def sign_quad(x, y, D):
    if y < 0:
        return -sign_quad(-x, -y, D)
    if x >= 0:
        return int(bool(x or y))
    return 1 if D*y*y > x*x else -1


def middle(s, sign):
    # Enumerate all products, including a single 1 after the empty product.
    todo = [("", 1, 0, 0, 1)]
    while todo:
        w, a, b, c, d = todo.pop()
        if d == s and a*d-b*c == sign:
            yield w, b, c
        for j in (1, 2, 3):
            if c+d*j <= s:
                todo.append((w+str(j), b, a+b*j, d, c+d*j))


def point_test(arms, p, q, D, candidates):
    def cmp(z, t):
        return sign_quad(z[0]-t[0], z[1]-t[1], D)

    def inc(z, n):
        return (z[0]+n, z[1])

    def inv(z):
        r, v = z
        f = r*r-D*v*v
        return (r/f, -v/f)

    def add(z, t):
        return (z[0]+t[0], z[1]+t[1])

    def outward(x, y):
        # Test the actual off-center heights at the first 96 digits in this direction.
        z, t = x, inv(inc(y, 3))
        for i in range(96):
            if cmp(z, (0,0)) <= 0 or cmp(z, (1,0)) >= 0:
                return "range"
            f = inv(z)
            if cmp(add(f, t), (p, q)) > 0:
                return "excess"
            j = sum(cmp(f, (k, 0)) > 0 for k in (1, 2, 3, 4))
            assert 1 <= j <= 3
            z, t = inc(f, -j), inv(inc(t, j))
        return None

    assert cmp((p,q), (F(39,10),0)) > 0 and cmp((p,q), (F(41,10),0)) < 0
    source = [data(*arm)[:2] for arm in arms]
    counts = {"range": 0, "excess": 0}
    retained = []
    for sign, s, X, Y in candidates:
        U = (F(X), F(Y))
        if cmp(U, (1,0)) <= 0:
            continue
        for w, j, k in middle(s, sign):
            x = inc(U, -3-F(j, s))
            y = inc(U, -3-F(k, s))
            # Check the two implied exterior fractions before using them.
            if any(cmp(z, (0,0)) <= 0 or cmp(z, (1,0)) >= 0 for z in (x, y)):
                counts["range"] += 1
                continue
            right = inv(inc(y, 3))
            for d in map(int, w[::-1]):
                right = inv(inc(right, d))
            assert inc(add(x, right), 3) == (p,q)
            reason = outward(x, right) or outward(right, x)
            if reason:
                counts[reason] += 1
                continue
            retained.append((s, sign, w, (x, right) == tuple(source),
                             (x, right) == tuple(source[::-1])))
    return dict(rejects=counts, retained=retained)


def solve(arms):
    x, y, D = data(*arms[0])
    u, v, E = data(*arms[1])
    assert E == D
    p, q = 3+x+u, y+v
    assert p*q != 0
    A = lcm((2*p).denominator, (p*p-D*q*q).denominator)
    f = factors(A)
    candidates = []
    test = ratios(f)
    for m in test:
        # U = (b-m*b')/(1-m**2)
        U, V = p/(1+m), q/(1-m)
        det = m*(U*U-D*V*V)
        if abs(det.numerator) != 1:
            continue
        s = isqrt(det.denominator)
        if s*s != det.denominator:
            continue
        sign = det.numerator
        assert p == U+m*U and q == V-m*V
        assert (U*U-D*V*V)*s*s*m == sign
        candidates.append((sign, s, str(U), str(V)))
    checks = point_test(arms, p, q, D, candidates) if candidates else None
    return dict(p=str(p), q=str(q), D=D, A=A, factors=f,
                ratios=len(test), candidates=candidates, checks=checks)


ARMS = {
    "1R": (("1213444311", "313121313111"), ("13123131", "213131113131")),
    "2L": (("1213443113", "131213131113"), ("1312311313", "121313111313")),
    "2R": (("1213313121", "313111313121"), ("1312313121", "313111313121")),
    "3L": (("12133313", "121313111313"), ("13123313", "121313111313")),
    "3R": (("12132131312133313", "121313111313"), ("13123131", "213131113131")),
    "4L": (("1213443113", "131213131113"), ("1312312313", "121313111313")),
    "4R": (("1213444311", "313121313111"), ("1312311131", "312131311131")),
    "3.95155L": (("112232", "111333"), ("212123112232", "111333")),
    "3.963358R": (("1121121211321", "111333"), ("2111111", "331113")),
    "4.0601L": (("13322", "213331"), ("322", "213331")),
    "4.0601R": (("1332311111323112311132211132", "213331"),
                ("322331332311111323112311132211132", "213331")),
    "4.08053R": (("123311231", "111323"), ("2111133223", "323111")),
    "4.08063R": (("1233122", "111323"), ("21111321321", "111323")),
    "4.08063L3": (("123312211132", "3313"), ("21111321321111", "3313")),
}


if __name__ == "__main__":
    print(json.dumps({label: solve(arms) for label, arms in ARMS.items()}, indent=2))
