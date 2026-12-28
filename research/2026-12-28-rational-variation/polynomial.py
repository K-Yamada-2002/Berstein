"""Rational sub- and super-eigenfunction tests on the whole ternary hull."""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from hashlib import sha256
from math import ceil, floor
import json
import sys

from chart import INNER, OUTER, exact, fiber, minimize, synchronous


BITS = 90
S = 1 << BITS
R = F(3, 10)


def log_interval(x):
    # log x from atanh, with a two-sided geometric bound.
    h = (x-1)/(x+1)
    assert abs(h) <= F(3, 4)
    n = 135
    y = F(0)
    for k in reversed(range(n)):
        y = F(1, 2*k+1) + h*h*y
    t = 2*h*y
    e = 2*abs(h)**(2*n+1)/((2*n+1)*(1-h*h))
    return t-e, t+e


def leading(b, p):
    with localcontext() as c:
        c.prec = 60
        guess = int(S*(Decimal(b.numerator)/b.denominator)**(-Decimal(p.numerator)/p.denominator))
    lo, hi = log_interval(b)
    assert 0 < guess < S and p > 0
    assert log_interval(F(guess, S))[1]+p*hi < 0
    assert log_interval(F(guess+1, S))[0]+p*lo > 0
    return guess


def terms(p, digit, m):
    """Enclose each column and its absolute tail in units of 1/S."""
    assert 0 < p < 2 and digit in (1, 2, 3)
    b = F(2*digit+1, 2)
    base = leading(b, p)
    N = m+35
    col = [F(1)]
    for n in range(1, N+1):
        col.append(col[-1]*(p+n-1)/(b*n))
    answer = []
    for k in range(m+1):
        # b^{-p} col[n] is the desired coefficient.
        low = [floor(min(base*v, (base+1)*v)) for v in col]
        high = [ceil(max(base*v, (base+1)*v)) for v in col]
        err = max(y-x for x, y in zip(low[:m+1], high[:m+1]))
        tail = 4*F(5, 2)**k*R**(N+1)*S
        tail += sum(max(abs(low[j]), abs(high[j]))*R**j for j in range(m+1, N+1))
        answer.append((low[:m+1], err, ceil(tail)))
        # Multiply by 1/2 - 1/(b-t). Only earlier coefficients are needed.
        q, nxt = F(0), []
        for v in col:
            q = (v+q)/b
            nxt.append(v/2-q)
        col = nxt
    return answer


def candidate(rows, mats, m, rounds):
    # Only a search for a polynomial. Packing m+1 columns in a single
    # integer speeds up the trial iteration. The test below does not
    # use packing or require the candidate to be a power iterate.
    bits = 2*BITS + 26
    mid = 1 << (bits-1)
    mask = (1 << bits)-1
    bias = sum(mid << (bits*j) for j in range(m+1))
    packed = [[sum(v << (bits*j) for j, v in enumerate(column)) for column, e, t in mat]
              for mat in mats]
    arcs = [[(j, packed[d]) for d, j in enumerate(row) if j >= 0] for row in rows]
    f = [[S]+[0]*m for _ in rows]
    for _ in range(rounds):
        g = []
        for i, targets in enumerate(arcs):
            y = bias+sum(a*v for j, col in targets for a, v in zip(col, f[j]))
            z = []
            for w in f[i]:
                z.append(((y & mask)-mid+w*S) >> (BITS+1))
                y >>= bits
            g.append(z)
        f = g
    return f


def test(rows, s, direction, m, rounds):
    assert direction in (-1, 1)
    mats = [terms(2*s, d, m) for d in (1, 2, 3)]
    f = candidate(rows, mats, m, rounds)
    # power[j] / unit = R^j
    unit = R.denominator**m
    power = [R.numerator**j*R.denominator**(m-j) for j in range(m+1)]
    min_f, min_diff = None, None
    for i, row in enumerate(rows):
        positive = f[i][0]*unit-sum(abs(x)*k for x, k in zip(f[i][1:], power[1:]))
        assert positive > 0
        error = 0
        diff = [-S*x for x in f[i]]
        for d, dest in enumerate(row):
            if dest < 0:
                continue
            for x, (col, er, tail) in zip(f[dest], mats[d]):
                # er is a coefficient bound. Sum R^j < 2.
                error += abs(x)*(2*er+tail)
                for j, a in enumerate(col):
                    diff[j] += x*a
        margin = (direction*diff[0]-error)*unit
        margin -= sum(abs(x)*k for x, k in zip(diff[1:], power[1:]))
        assert margin > 0, (i, margin, s, direction)
        min_f = positive if min_f is None else min(min_f, positive)
        min_diff = margin if min_diff is None else min(min_diff, margin)
    return dict(tested=str(s), test="lower" if direction == 1 else "upper",
                states=len(rows), edges=sum(j >= 0 for row in rows for j in row),
                degree=m, iterations=rounds, scale=str(S), unit=str(unit),
                min_positive_numerator=str(min_f), min_residual_numerator=str(min_diff),
                witness_sha256=sha256(json.dumps(f, separators=(",", ":")).encode()).hexdigest())


def language(bans):
    dfa = fiber.DFA(bans)
    old = set(range(len(dfa.nxt)))
    while True:
        new = ({j for i in old for j in dfa.nxt[i] if j in old} &
               {i for i in old if any(j in old for j in dfa.nxt[i])})
        if old == new:
            break
        old = new
    renumber = {i: n for n, i in enumerate(sorted(old))}
    return [tuple(renumber.get(j, -1) for j in dfa.nxt[i]) for i in sorted(old)]


def run(requests):
    rows = {}
    if set(requests) & {"DL", "DU"}:
        c, g, _ = exact()
        L = synchronous(c, g)[0]
        rows["DL"] = rows["DU"] = minimize(L)[0]
    rows["dL"], rows["dU"] = language(INNER), language(OUTER)
    jobs = {
        "dL": ("0.68258142", 1, 18, 170),
        "dU": ("0.68258398", -1, 18, 170),
        "DL": ("0.316859440881258", 1, 28, 840),
        "DU": ("0.316859440881259", -1, 28, 840),
    }
    for label in requests:
        s, d, m, rounds = jobs[label]
        yield label, test(rows[label], F(s), d, m, rounds)


if __name__ == "__main__":
    print(json.dumps(dict(run(sys.argv[1:] or ["dL", "dU", "DL", "DU"])), indent=2))
