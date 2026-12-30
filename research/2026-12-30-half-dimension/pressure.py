"""Polynomial test vectors at exponent 1/2, with an exact positivity check."""
from math import comb
from functools import lru_cache

from language import require


def leading(d, n, k):
    h = 2*d+1
    a = sum(2*comb(k, j)*(-4)**j*comb(n+j, j)*h**(k-j) for j in range(k+1))
    return a, h**(k+n+1)


def iterate(rows, m, rounds, bits):
    """Deterministic proposal. No assumption on truncation, carry or convergence."""
    width = 2*bits+31
    half = 1 << (width-1)
    mask = 2*half-1
    bias = sum(half << (width*j) for j in range(m+1))

    def block(d, k):
        total = 0
        for n in range(m+1):
            a, b = leading(d, n, k)
            total += ((a << bits)//b) << (width*n)
        return total
    cols = [[block(d, k) for k in range(m+1)] for d in (1, 2)]
    v = [[1 << bits] + [0]*m for _ in rows]
    arcs = [[(j, cols[i]) for i, j in enumerate(row) if j >= 0] for row in rows]
    for _ in range(rounds):
        y = []
        for edges in arcs:
            q = bias + sum(c*x for j, f in edges for c, x in zip(f, v[j]))
            z = []
            for _ in range(m+1):
                z.append(((q & mask)-half) >> bits)
                q >>= width
            y.append(z)
        v = y
    return v


def mul(*polys):
    v = [1]
    for p in polys:
        z = [0]*(len(p)+len(v)-1)
        for i, a in enumerate(v):
            for j, b in enumerate(p):
                z[i+j] += a*b
        v = z
    return v


@lru_cache(None)
def bern(m):
    D, U = (6, 6), (-3, 2)
    V = [(6*h+3, 6*h-2) for h in (3, 5)]
    W = [(a-24, b-24) for a, b in V]
    base = mul(*([V[0], V[1]]*(m+1)))
    mats = [[mul([-1], base, *([U]*k+[D]*(m-k))) for k in range(m+1)]]
    for d in range(2):
        p = mul([2], *([D, V[1-d]]*(m+1)))
        mats.append([mul(p, *([W[d]]*k+[V[d]]*(m-k))) for k in range(m+1)])
    return mats


def pressure(g, v, m, sign):
    mats = bern(m)
    require(sign in (-1, 1) and len(g) == len(v))
    pos, margin = [], []
    for i, (a, b) in enumerate(g):
        f = v[i]
        require(len(f) == m+1 and all(type(x) is int for x in f))
        pos.append((f[0] << m) - sum(abs(z) << (m-j) for j, z in enumerate(f) if j))
        require(pos[-1] > 0, i, pos[-1])
        total = [0]*(3*m+3)
        for j, mat in zip((i, a, b), mats):
            if j < 0:
                continue
            for x, row in zip(v[j], mat):
                require(len(row) == len(total))
                for r, y in enumerate(row):
                    total[r] += x*y
        lo = min(t*sign for t in total)
        require(lo > 0, i, total.index(lo*sign), lo)
        margin.append(lo)
    return {"positivity": min(pos), "margin": min(margin),
            "index": margin.index(min(margin)), "signed_coefficients": len(g)*(3*m+3)}
