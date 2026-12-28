#!/usr/bin/env python3
"""Integer checks of the two exterior factors in the finite formulas."""
from functools import cache
from itertools import product
import json


@cache
def mat(w):
    a, b, c, d = 1, 0, 0, 1
    for digit in w:
        a, b, c, d = b, a+digit*b, d, c+digit*d
    return a, b, c, d


def words(maxlength):
    for n in range(maxlength+1):
        yield from product(range(1, 5), repeat=n)


def check():
    cross = 0
    smallest = 100
    for v in words(5):
        for i, k in product((3, 4), repeat=2):
            # Split i V k between the two special positions.
            for u in [v+(k,), v[::-1]+(i,)]:
                a, b, c, d = mat(u)
                assert abs(a*d-b*c) == 1 and c >= 0 and d >= 3
                smallest = min(d, smallest)
                cross += 1

    count = 0
    for word in words(4):
        for cut in range(len(word)+1):
            u, v = word[:cut], word[cut:]
            a, b, c, d = mat(u)
            e, f, g, h = mat(v)
            for i in range(1, 5):
                o = u[::-1]+(i,)+v
                p, q, r, s = mat(o)
                for w in ((1,), (4, 3), (3, 2, 1), (1, 3, 1, 2)):
                    j, z, x, m = mat(w)
                    # Evaluate at x/m, z/m without using floating point.
                    left, right = c*x+d*m, g*z+h*m
                    lhs = x*(p*z+q*m)+m*(r*z+s*m)
                    rhs = i*left*right+(a*x+b*m)*right+(e*z+f*m)*left
                    assert lhs == rhs
                    aa, _, _, dd = mat(o+w)
                    assert m*(aa+dd) == lhs+p*(j*m-x*z)
                    assert j*m-x*z == (-1)**len(w)
                    count += 1
    return {"cross_maps": cross, "min_continuant": smallest,
            "marked_trace_identities": count}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
