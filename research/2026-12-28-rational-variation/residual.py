"""Second rational pressure test. Reuse the trial polynomials only.

The analytic columns now come from a differential equation.
"""
from fractions import Fraction as F
from hashlib import sha256
from math import ceil
from pathlib import Path
import json

import polynomial as p


B = 10**34
R = F(3, 10)
N = 77


def small_log(x):
    assert F(1) <= x <= F(3, 2)
    v = x-1
    y = F(0)
    for k in range(130, 0, -1):
        y = v*(F(1, k)-y)
    return y, y+v**131/131


def positive_log(x):
    assert x >= 1
    a = F(3, 2)
    l, h = small_log(a)
    n = 0
    while x > a:
        x /= a
        n += 1
    u, v = small_log(x)
    return u+n*l, v+n*h


def factor(b, t):
    # bracket b^(-t) by an integer times 1/B, with room on both sides
    from decimal import Decimal, localcontext
    with localcontext() as context:
        context.prec = 55
        y = int(B*(Decimal(b.numerator)/b.denominator)**(-Decimal(t.numerator)/t.denominator))
    l, h = positive_log(b)
    assert positive_log(F(B, y-1))[0] > h*t
    assert positive_log(F(B, y+1))[1] < l*t
    return y


def columns(digit, t, m):
    b = F(1, 2)+digit
    y = factor(b, t)
    table = []
    for k in range(m+1):
        z, w = (F(1, 2)-1/b)**k, F(0)
        row = []
        for n in range(N+1):
            a = round(y*z)
            row.append((a, 1+ceil(abs(z))))
            z, w = (((t*(b-2)-2*k+(2*b-2)*n)*z-(t+n-1)*w) /
                    (b*(b-2)*(n+1))), z
        table.append(row)
    return table


def recompute(rows, data):
    s, m, steps = F(data["tested"]), data["degree"], data["iterations"]
    guess = p.candidate(rows, [p.terms(2*s, d, m) for d in (1, 2, 3)], m, steps)
    assert sha256(json.dumps(guess, separators=(",", ":")).encode()).hexdigest() == data["witness_sha256"]
    tables = [columns(d, 2*s, m) for d in (1, 2, 3)]
    results = []
    unit = 10**N
    powers = [int(unit*R**k) for k in range(N+1)]
    for i, row in enumerate(rows):
        z = guess[i]
        assert sum(abs(x)*R**k for k, x in enumerate(z[1:], 1)) < z[0]
        coeff = [-B*x for x in z]+[0]*(N-m)
        err = [0]*(N+1)
        for j, table in zip(row, tables):
            if j < 0:
                continue
            for x, col in zip(guess[j], table):
                for n, (a, e) in enumerate(col):
                    coeff[n] += a*x
                    err[n] += e*abs(x)
        if data["test"] == "upper":
            coeff[0] *= -1
        cost = sum((abs(x)+e)*r for x, e, r in zip(coeff[1:], err[1:], powers[1:]))
        # At |z|=1, each of the three source series has modulus <=4(5/2)^k.
        size = sum(sum(abs(x)*F(5, 2)**k for k, x in enumerate(guess[j]))
                   for j in row if j >= 0)
        tail = ceil(B*unit*4*size*R**(N+1)/(1-R))
        residual = (coeff[0]-err[0])*unit-cost-tail
        assert residual > 0
        results.append(residual)
    return str(min(results))


if __name__ == "__main__":
    c, g, _ = p.exact()
    T = p.minimize(p.synchronous(c, g)[0])[0]
    rows = dict(dL=p.language(p.INNER), dU=p.language(p.OUTER), DL=T, DU=T)
    data = json.loads(Path(__file__).with_name("pressure.json").read_text())
    assert set(data) == set(rows)
    print(json.dumps({k: recompute(rows[k], x) for k, x in data.items()}, indent=2))
