"""Force the two outward prefixes at the smaller golden-ratio centers."""
from fractions import Fraction as F
import json

from audit import A, B, S, T, h, hull, matrix

EPS = F(1, 10**15)


def classify(n):
    left, right = "1"*n+"12", "1"*n+"21"

    def value(word, t):
        a, b, c, d = matrix(word)
        return (a*t+b)/(c*t+d)

    lo, hi = sorted(3+value(left, t)+value(right, t) for t in (A, B))
    assert F("4.23") < lo-EPS < hi+EPS < F("4.25")
    todo = [("", "")]
    leaves = []
    outside = excessive = 0
    for x, y in todo:
        l, u = hull(x)
        v, w = hull(y)
        if 3+u+w < lo-EPS or 3+l+v > hi+EPS:
            outside += 1
            continue
        if n == 4:
            word = x[::-1]+"3"+y
            if any(3+hull(word[:i][::-1])[0]+hull(word[i+1:])[0] > hi+EPS
                   for i, digit in enumerate(word) if digit == "3"):
                excessive += 1
                continue
        if any(x.startswith(p+"11111") and y.startswith(q+"11111")
               for p, q in ((left, right), (right, left))):
            leaves.append((x, y))
            continue
        assert max(len(x), len(y)) <= n+16 and len(todo) < 3000
        if u-l >= w-v:
            todo.extend((x+d, y) for d in "123")
        else:
            todo.extend((x, y+d) for d in "123")
    assert len(leaves) == 2
    assert sum(x.startswith(left) for x, y in leaves) == 1
    return dict(n=n, nodes=len(todo), outside=outside, excessive=excessive,
                survivors=sorted(leaves))


def check():
    assert S*S < 5 < T*T
    bound = F(".422")
    # For n >= 3, the outer factors of the inner identity use |p| <= r^3.
    delta = bound*h**3/S
    small = F(".139")*bound*h**5
    assert F(".191")/(1+small)/(1+delta)**2-h*bound/(1-small)/(1-delta)**2 > F(".02")
    assert F(".191") > h*bound
    assert 2*bound**2*h**3/(S-h**3*bound) < F(".01")
    assert h*F(".174") < F(".153")
    return dict(epsilon=str(EPS), margin="0.02", runs=[classify(n) for n in range(3, 16)])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    print(json.dumps(check(), indent=2))
