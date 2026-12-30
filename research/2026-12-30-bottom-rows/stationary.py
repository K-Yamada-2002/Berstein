"""Finite rational windows of stationary values. Small instances only."""
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
import sys


def mul(X, Y):
    a, b, c, d = X
    e, f, g, h = Y
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)


I = (1, 0, 0, 1)
LETTERS = [(0, 1, 1, i) for i in range(5)]


def matrix(word):
    B = I
    for k in word:
        B = mul(B, LETTERS[k])
    return B


def upper(B):
    a, b, c, d = B
    return (a+b, c+d) if a*d > b*c else (b, d)


def words(N):
    def visit(B, w):
        a, b, c, d = B
        if d >= N:
            costs = []
            for i, k in enumerate(w):
                if k >= 3:
                    h, l = upper(matrix(w[i+1:]))
                    costs.append((k*l+h, l, matrix(w[:i][::-1])))
            yield (c, d, a, b, w, tuple(costs))
        for k in range(1, 5):
            if c+k*d > 2*N:
                break
            yield from visit((b, a+k*b, d, c+k*d), w+(k,))
    yield from visit(I, ())


def guard(B, H, j, p, q):
    for C, D in ((B, H), (H, B)):
        if C[5]:
            c, d, a, b = D[:4]
            inward = mul(LETTERS[j], (a, b, c, d))
            for h, l, Y in C[5]:
                r, s = upper(mul(Y, inward))
                if (h*s+r*l)*q > p*l*s:
                    return False
    return True


def test(B, H, N):
    c, d, a, b = B[:4]
    e, f, A, F = H[:4]
    u, v = e-c, d-f
    # The stationary tail is v/u, with u positive here.
    assert 2*u <= 5*v and 7*v <= 3*u and u > 0
    q = c*v+d*u
    assert q == e*v+f*u and q == d*e-f*c
    value = (a+A)*v+(b+F)*u
    j = 3 if value >= q else 4
    p = j*q+value
    if 100*p < 408*q or 100*p > 454*q:
        return
    if guard(B, H, j, p*N*N-20*q, q*N*N):
        return (p, q, j)


def enumerate_pairs(n):
    N = 2**n
    W = list(words(N))
    groups = defaultdict(list)
    for H in W:
        groups[H[1], len(H[4]) % 2].append(H)
    for g in groups.values():
        g.sort()
    candidates = hits = 0
    centers = Counter()
    samples = {}
    for B in W:
        c, d = B[:2]
        parity = 1 - len(B[4]) % 2
        for v in range(1, min(d-N, 3*(2*N-c)//7)+1):
            f = d-v
            low = c + max((7*v+2)//3, (N+100000*n-1)//(100000*n))
            high = c + min(5*v//2, 100*N//n)
            if high < low:
                continue
            g = groups[f, parity]
            for i in range(bisect_left(g, (low,)), bisect_right(g, (high+1,))):
                H = g[i]
                candidates += 1
                sol = test(B, H, N)
                if sol is None:
                    continue
                p, q, j = sol
                hits += 1
                centers[Fraction(p, q)] += 1
                samples.setdefault(j, (B[4], H[4], p, q, H[0]-c, v))
    print("N", N, "words", len(W), "pairs", candidates, "passing", hits,
          "distinct", len(centers))
    for j, (P, Q, p, q, u, v) in sorted(samples.items()):
        print("sample", j, "".join(map(str, P)), "".join(map(str, Q)),
              "height", Fraction(p, q), "tail", Fraction(v, u))
    return centers


def report(n, centers):
    start, end = Fraction(41, 10), Fraction(113, 25)
    width = Fraction(1, n*4**n)
    prev = start
    gaps = []
    h = sha256()
    for c, number in sorted(centers.items()):
        h.update(f"{c} {number}\n".encode("ascii"))
        left = max(start, c-width)
        right = min(end, c+width)
        if left >= right:
            continue
        if prev < left:
            gaps.append((prev, left))
        prev = max(prev, right)
    if prev < end:
        gaps.append((prev, end))
    # Outward sum using a fixed denominator, without forming a huge lcm.
    unit = 10**15
    loss_lo = sum(int(unit*(b-a)) for a, b in gaps)
    print("sha256", h.hexdigest())
    print("gaps", len(gaps), "loss / 10^-15 in",
          (loss_lo, loss_lo+len(gaps)))
    if gaps:
        print("widest", *max(gaps, key=lambda x: x[1]-x[0]))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("use assertions")
    for arg in sys.argv[1:]:
        n = int(arg)
        assert 1 <= n <= 8
        report(n, enumerate_pairs(n))
