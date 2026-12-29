"""Exact bounded checks for window tests and the signed form at a cut."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json


@lru_cache(None)
def value(w, tail=F(0)):
    for i in reversed(w):
        tail = 1/(i+tail)
    return tail


def count_windows(n, l):
    # Two possibly adjacent categories with disjoint membership at each site.
    # Compare the full count with evaluation using only the stated summary.
    @lru_cache(None)
    def kind(w):
        h = w[l]+value(w[:l][::-1])+value(w[l+1:])
        return 0 if F("4.08") <= h < F("4.32") else 1 if F("4.32") <= h < F("4.5") else 2

    @lru_cache(None)
    def counts(w):
        z = Counter(kind(w[i:i+2*l+1]) for i in range(len(w)-2*l))
        return z[0], z[1]

    summaries = [set() for _ in range(n+1)]
    total = tested = 0
    for w in product((1, 2, 3), repeat=n):
        total += 1
        expected = counts(w)
        for j in range(n+1):
            a, b = counts(w[:j])
            end = w[max(0, j-2*l):j]
            summaries[j].add((a, b, end))
            c, d = counts(end+w[j:])
            assert (a+c, b+d) == expected
            tested += 1
    assert all(len(x) <= (n+1)**2*4**(2*l+1) for x in summaries)
    return dict(length=n, radius=l, words=total, cuts=tested,
                classes=[len(x) for x in summaries])


def signs():
    counter = Counter()
    near = 0
    # Fix either possible orientation. Include the first two denominators,
    # which can agree when the observed arm starts with 1.
    for w in product((1, 2, 3), repeat=5):
        for z, y in product((F(2, 7), F(3, 5)), (F(7, 19), F(5, 7))):
            x = value(w, z)
            t = 3+x+y
            if not 4 < t < F("4.39"):
                continue
            a, b, c, d = 1, 0, 0, 1
            for j, i in enumerate(w, 1):
                h = i+value(w[:j-1][::-1], 1/(3+y))+value(w[j:], z)
                P, Q = b, d
                for side in (0, 1):
                    p, root = (-3*Q-P, y) if side else (P, x)
                    v = (p-Q*root)*(p-Q*(root-t))
                    assert v == (-1)**j*t/h
                    assert abs(v)-1 == (t-h)/h
                    counter[side, (-1)**j] += 1
                    if 1 <= abs(v) <= F(11, 10):
                        near += 1
                        assert abs(2*(p-Q*root)+Q*t) >= 2*Q
                a, b, c, d = b, a+i*b, d, c+i*d
    assert len(counter) == 4 and near > 0
    return dict(oriented=[[i, j, v] for (i, j), v in sorted(counter.items())],
                band=near)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(dict(cuts=[count_windows(8, l) for l in (1, 2)],
                          signs=signs()), indent=2))
