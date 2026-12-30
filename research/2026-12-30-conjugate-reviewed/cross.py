"""Small-range cross-check with direct polynomial substitution and prefix tests."""
from collections import defaultdict
from math import gcd, isqrt
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def products(n):
    # No Euclidean algorithm or choice of canonical expansion.
    stack = [(1, 0, 0, 1, "")]
    result = defaultdict(list)
    while stack:
        a, b, c, d, w = stack.pop()
        if b <= c:
            result[d, a*d-b*c].append((b, c, w))
        for digit in (1, 2, 3):
            if c+d*digit <= n:
                stack.append((b, a+digit*b, d, c+digit*d, w+str(digit)))
    return result


def prefix(p, e, den, D):
    # (p+e sqrt(D))/den with den positive. Compare with all trial digits.
    a, b, c, d = 1, 0, 0, 1
    def above(u, v):
        # test (p+e sqrt(D))/den > u/v
        v0 = den*u-p*v
        if e == 1:
            return v0 < 0 or D*v*v > v0*v0
        return v0 < 0 and D*v*v < v0*v0
    if not above(0, 1) or above(1, 1):
        return False
    for _ in range(64):
        odd = a*d < b*c
        for t in (1, 2, 3):
            # F_w(1/t), F_w(1/(t+1)), reversed after odd length.
            if (above(a+b*t, c+d*t) == odd and
                    above(a+b*(t+1), c+d*(t+1)) != odd):
                a, b, c, d = b, a+b*t, d, c+d*t
                break
        else:
            return False
    return True


def rows(N):
    words = products(N*N)
    for l in range(1, N+1):
        for n in range(-l+1, N//l+1):
            if not n or abs(n) == l or abs(n)*l > N:
                continue
            for h in range(1, N//(l*abs(n))+1):
                M = h*abs(n*n-l*l)
                base = l*abs(n)*h
                for s in range(1, M+1):
                    if M % s or s*s % h:
                        continue
                    for sg in (1, -1):
                        if not words.get((s, sg)):
                            continue
                        step = s//gcd(s, h*(n+sg*l))
                        start, stop = 3*l*s-l, 5*l*s+abs(n)
                        for t in range(start+(-start) % step, stop+1, step):
                            # Form the raw polynomial for b, then divide by content.
                            C = l*l+n*n+sg*(t*t-2*l*n)
                            if (C*h) % (s*s):
                                continue
                            B = -s*t*(n+sg*l)
                            A = s*s*l*n
                            if abs(A)//gcd(A, B, C) != base or gcd(l, n, t) != 1:
                                continue
                            D = t*t-4*l*n
                            if D <= 0 or isqrt(D)**2 == D:
                                continue
                            # Bound U directly, then the two evaluations U+sg/(s^2 U).
                            scale = 10**18
                            lo = isqrt(D*scale**2)
                            for e in (1, -1):
                                u = t*scale+(lo if e > 0 else -lo-1)
                                v = 2*l*s*scale
                                if u < 3*v or u >= 5*v:
                                    continue
                                if (25*(u*u*s*s+sg*v*v) >= 108*u*v*s*s or
                                        10*((u+1)**2*s*s+sg*v*v) <= 41*(u+1)*v*s*s):
                                    continue
                                assert (25*((u+1)**2*s*s+sg*v*v) < 108*(u+1)*v*s*s
                                        and 10*(u*u*s*s+sg*v*v) > 41*u*v*s*s)
                                for q, r, w in words[s, sg]:
                                    if all(prefix(t-2*l*(3*s+j), e, 2*l*s, D)
                                           for j in (q,r)):
                                        yield f"{base} {l} {n} {s} {t} {e} {w or '.'}"


if __name__ == "__main__":
    N = 100
    theirs = [line for line in Path(sys.argv[1]).read_text().splitlines()
              if int(line.split()[0]) <= N]
    ours = sorted(rows(N))
    assert ours == sorted(theirs)
    print(f"{len(ours)} matched at A <= {N}")
