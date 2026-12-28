"""A forced second height close to the end of the marked interval."""
from fractions import Fraction as F
from functools import cache
import json


if not __debug__:
    raise SystemExit("enable assertions")
CAP = F("4.31207")
TESTS = [
    ("4.366461816531", "4.366461816535", 21),
    ("4.366461817", "4.3664618195", 18),
    ("4.36646184", "4.36646204", 16),
    ("4.3664698", "4.3664702", 12),
]


@cache
def hull(w):
    if not w:
        return F(5, 19), F(19, 24)
    a, b = hull(w[1:])
    return 1/(int(w[0])+b), 1/(int(w[0])+a)


def exclude(low, high, last):
    l, h = F(low), F(high)
    assert 4 < CAP < l < h < F("4.4")
    def violation(w, i):
        a, b = hull(w[:i][::-1])
        x, y = hull(w[i+1:])
        return 3+a+x > CAP and (3+b+y < l or 3+a+x > h)
    survivors = [("", "")]
    log = []
    for k in range(1, last+1):
        pairs = []
        for left, right in survivors:
            for a in "123":
                x = left+a
                u, v = hull(x)
                for b in "123":
                    y = right+b
                    if y < x:
                        continue  # reversal symmetry
                    r, s = hull(y)
                    if 3+u+r > h or 3+v+s < l:
                        continue
                    block = x[::-1]+"3"+y
                    if not any(violation(block, i) for i,d in enumerate(block)
                               if d == "3" and i != k):
                        pairs.append((x,y))
        survivors = pairs
        log.append(len(pairs))
        if not pairs:
            break
    assert not survivors and len(log) == last
    return dict(left=low, right=high, counts=log)


def proof():
    a,b = hull("")
    assert all(a <= hull(d)[0] < hull(d)[1] <= b for d in "123")
    return dict(ceiling=str(CAP), excluded=[exclude(*row) for row in TESTS])


if __name__ == "__main__":
    print(json.dumps(proof(), indent=2))
