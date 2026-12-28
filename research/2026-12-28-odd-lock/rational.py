"""Rigorous translated-cylinder search, with integer Farey tests."""
from math import isqrt
from fractions import Fraction

from periods import reject


U = 10**64
N = 10**8
J = 263*U//1000, 792*U//1000
T = 412738*U//100000


def root(a, b, d, c):
    return (a*U + isqrt(b*b*d*U*U))//c


X, Y = root(-419, 65, 61, 246), root(78, 2, 26, 115)


def span(a, b, c, d, r, s, l, h):
    # Prefix matrix, incoming past, unread future, full arm.
    i = (l*a + U*b)*U//(l*c + U*d)
    j = (h*a + U*b)*U//(h*c + U*d)
    return a,b,c,d, r,s,l,h, min(i,j),max(i,j)+1


def kids(m):
    a,b,c,d, r,s,l,h, _,_ = m
    rr, ss = U*U//h, U*U//l + 1
    for k in (1, 2, 3):
        u = k*U
        v, w = max(J[0], rr-u), min(J[1], ss-u, T-u-r)
        if v <= w:
            yield span(b,a+k*b,d,c+k*d, U*U//(u+s),U*U//(u+r)+1,v,w)


def candidate(p, q):
    # Certified bracket of the midpoint. A rational inside, if any,
    # has to be one of the endpoints (or the exact midpoint).
    a,b,c,d = 0,1,1,0
    x,y = p+q, 2*U
    while True:
        k, z = divmod(x, y)
        if b + k*d > N:
            break
        a,b,c,d = c,d,a+k*c,b+k*d
        if z == 0:
            assert c*2*U == d*(p+q)
            return Fraction(c,d)
        x,y = y,z
    k = (N-b)//d
    a,b = a+k*c,b+k*d
    assert 1 <= b <= N and 1 <= d <= N and b+d > N
    assert abs(a*d-b*c) == 1
    assert (a*2*U-b*(p+q)) * (c*2*U-d*(p+q)) < 0
    for i,j in ((a,b),(c,d)):
        if p*j <= i*U <= q*j:
            return Fraction(i,j)
    return None


def run():
    start = span(1,0,0,1, *J,*J)
    st = [(start, start)]
    n = m = 0
    hits = set()
    while st:
        x,y = st.pop()
        n += 1
        p = max(x[-2]-X-1, Y-y[-1])
        q = min(x[-1]-X, Y+1-y[-2])
        if p > q:
            continue
        if (q-p)*N*N < U:
            m += 1
            r = candidate(p,q)
            if r is not None:
                hits.add(r)
            continue
        if x[-1]-x[-2] > y[-1]-y[-2]:
            for z in kids(x):
                st.append((z,y))
        else:
            for z in kids(y):
                st.append((x,z))

    assert 0 in hits
    hits.remove(0)
    depth = 0
    for t in hits:
        p,q = t.as_integer_ratio()
        x = reject(-419*q+246*p, 65*q, 61, 246*q)
        y = reject(78*q-115*p, 2*q, 26, 115*q)
        failures = [i for i in (x,y) if i is not None]
        assert failures, t
        depth = max(depth, min(failures))
    print("denominator at most", N, "visited", n, "Farey tests", m)
    print("nonzero candidates rejected", len(hits), "by digit", depth)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    run()
