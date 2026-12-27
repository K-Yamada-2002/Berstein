"""Small rational checks only. The limiting and analytic arguments are in the notes."""
from fractions import Fraction as Q
from itertools import product
import json


def bounds():
    # For a comparison x^(11/10) < y, take tenth powers.
    b = Q(55, 100)
    sizes = [(618, 358), (579, 402)]
    for x in [0, 1]:
        for i in [1, 2]:
            assert ((1 + b * x) / (i + b + x)) ** 11 < Q(sizes[x][i-1], 1000)**10
    assert all(sum(row) < 1000 for row in sizes)
    a = [Q(i, 100) for i in [88, 100, 47]]
    c = [Q(i, 100) for i in [204, 300, 387]]
    u = [Q(i, 1000) for i in [401, 298, 106]]
    for i in range(3):
        assert (a[i] / u[i]) ** 10 > c[i] ** 11
        assert c[i] == i + Q(3, 2) + Q((54, 50, 37)[i], 100)
    tests = []
    for j in range(3):
        child = [i for i in range(3) if abs(i-j) <= 1]
        total = sum(u[i] for i in child)
        v = sum(u[i]/c[i] for i in child)/total
        b = c[j] - j - Q(3, 2)
        for x in [0, 1]:
            slope = (1+b*x)/(1+v*(x-Q(1, 2)))
            factor = (total/a[j])**10 * slope**11
            assert factor > Q(102, 100)**10
            tests.append(int(1000 * factor))
    # Constants in oscillation.md, frequency.md. log 2 > 1/2, log 16 < 3.
    assert Q(1, 2) - Q(104, 100)*(1-Q(55, 100)) > Q(3, 100)
    assert 64*Q(3, 100) > 1
    assert Q(1, 2)*Q(1, 10000) > Q(208, 100)*Q(1, 10**6)
    assert Q(1, 4) > Q(193+1, 10000)
    return {"upper_per_step_thousandths": [sum(row) for row in sizes],
            "lower_tenth_power_floor_thousandths": tests}


def matrix(v):
    a, b, c, d = 1, 0, 0, 1
    for i in v:
        a, b, c, d = b, a + i*b, d, c + i*d
    return a, b, c, d


def rotation_checks():
    # For the trace at a periodic point let Lambda be the larger eigenvalue.
    # One turn of denominator multiplication is Lambda. At a marked digit
    # the height is sqrt(discriminant) / b for the word starting there,
    # equivalently sqrt(discriminant) / c for the word ending there.
    tot = 0
    q = Q(41, 10)
    example = []
    for n in range(1, 9):
        count, unique = 0, 0
        for w in product([1, 2, 3], repeat=n):
            tot += 1
            m = [matrix(w[i:]+w[:i]) for i in range(n)]
            a, b, c, d = m[0]
            tr = a + d
            det = (-1)**n
            disc = tr**2 - 4*det
            assert disc > 0
            assert all(A+D == tr and A*D-B*C == det for A, B, C, D in m)
            assert matrix(w[::-1]) == (a, c, b, d)
            # Verify the chain rule in Q[Lambda]/(Lambda^2-tr Lambda+det).
            # For the rotation whose first digit is w[i], its fixed point
            # x=(Lambda-D)/C is (w[i]+next tail)^(-1).
            h, j = Q(1), Q(0)
            for A, B, C, D in m:
                h, j = (-h*D-j*det)/C, (h+j*(tr-D))/C
            assert (h, j) == (Q(tr, det), -Q(1, det))
            rows = [C for A, B, C, D in m]
            assert all(m[i][1] == rows[(i+1) % n] for i in range(n))
            high = Q(disc, min(rows)**2)
            count += high <= q*q
            unique += high > 16 and rows.count(min(rows)) == 1
            for i in range(1, n):
                left, right = matrix(w[:i]), matrix(w[i:])
                assert d == left[3]*right[3] + left[2]*right[1]
        example.append([n, count, unique])
    return {"total_words": tot,
            "length_H_le_4.1_unique_peak_above_4": example}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run with assertions enabled")
    print(json.dumps({**bounds(), **rotation_checks()}, indent=2))
