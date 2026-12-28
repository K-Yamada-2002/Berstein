"""Integer checks for the two quadratic arms of a centered entry value."""
from math import gcd, isqrt


def coefficients(t, n, modulus, scale):
    a, b = 0, 1
    result = []
    for _ in range(n):
        if b % modulus == 0:
            result.append(scale**2 * (b // modulus))
        a, b = b, a + t*b
    return result


def square_part(n):
    # Return the largest s such that s*s divides n.
    s = 1
    for k in range(2, 10001):
        if k*k > n:
            return s
        while n % (k*k) == 0:
            n //= k*k
            s *= k
        if n % k == 0:
            n //= k
    assert n < 10001**2
    return s


def reject(a, b, d, c):
    # (a+b*sqrt(d))/c, with b,c positive on input.
    assert b > 0 and c > 0
    if (a+isqrt(d*b*b)) // c != 0:
        return 0
    for i in range(1, 101):
        a, b, c = a*c, -b*c, a*a-d*b*b
        g = gcd(a, b, c)
        if c < 0:
            g = -g
        a, b, c = a//g, b//g, c//g
        v = isqrt(d*b*b)
        k = (a + (v if b > 0 else -v-1)) // c
        if k not in (1, 2, 3):
            return i
        a -= k*c
    return None


def run():
    assert 39**700 * 3**2000 > 10**2000
    assert 10**1100 * 3**2000 > 10**2000
    a = coefficients(39, 700, 13, 123)
    b = coefficients(10, 1100, 2, 115)
    g = {gcd(x,y) for x in a for y in b}
    roots = {square_part(v) for v in g}
    den = sorted({q for s in roots for q in range(1, s+1) if s%q == 0})
    print("units", len(a), len(b), "pairs", len(a)*len(b), "gcds", len(g))
    print("denominators", len(den), *den)
    count = depth = 0
    for q in den:
        for p in range(1-q, q):
            if p == 0 or gcd(p,q) != 1:
                continue
            x = reject(-419*q+246*p, 65*q, 61, 246*q)
            y = reject(78*q-115*p, 2*q, 26, 115*q)
            hits = [i for i in (x,y) if i is not None]
            assert hits, (p,q)
            count += 1
            depth = max(depth, min(hits))
    print("nonzero rationals excluded", count, "by digit", depth)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    run()
