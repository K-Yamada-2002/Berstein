# Kept as a separate script to avoid depending on the generator.
import json
from fractions import Fraction as F
from pathlib import Path


def matrix(w):
    a, b, c, d = 1, 0, 0, 1
    for x in reversed(w):
        a, b, c, d = c, d, a+int(x)*c, b+int(x)*d
    return a, b, c, d


def multiply(p, q):
    a, b, c, d = p
    x, y, z, t = q
    return a*x+b*z, a*y+b*t, c*x+d*z, c*y+d*t


def bilinear(coeff, left, right):
    a, b, c, d = matrix(left)
    v = multiply(multiply((a, c, b, d), coeff), matrix(right))
    return v if next(x for x in v if x) > 0 else tuple(-x for x in v)


def check(row):
    q = F(row["q"])
    n, d = (q-3).as_integer_ratio()
    u, v = row["entrance"]
    form, left, right = row["vertex"]
    assert bilinear((0, d, d, -n), u, v) == tuple(form)
    assert (u[-2:], v[-2:]) == (left, right)
    a, b, c, f = form
    values = [a*x*y+b*x+c*y+f for x in [0, 1] for y in [0, 1]]
    assert min(values) <= 0 <= max(values)
    assert len(row["loops"]) == 2
    for x, y in row["loops"]:
        assert bilinear(form, x, y) == tuple(form)
        assert x[-2:] == left and y[-2:] == right
    for pair in zip(*row["loops"]):
        assert len(pair[0]) == len(pair[1]) > 0 and pair[0] != pair[1]
    words = ['3'+u, '3'+v]
    for x, y in row["loops"]:
        words.extend([left+x, right+y])
    assert all(set(w) <= set('123') and '131' not in w for w in words)
    if q == F('4.1'):
        assert all('3' not in w for w in [u, v, *words[2:]])
        assert F(row['noncentral_upper']) == F(18, 5) < q
    else:
        assert F(row['noncentral_upper']) == 3+F(4, 5)+F(4, 9) < q
    Q = max(matrix(w)[-1] for p in row['loops'] for w in p)
    assert Q == row['max_Q'] and (4*Q*Q) < 2**27
    assert row['strict_dimension_lower'] == '1/27'


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    rows = json.loads(Path(__file__).with_name("examples.json").read_bytes())
    assert [r["q"] for r in rows] == ["41/10", "43/10"]
    for row in rows:
        check(row)
    print("Both entrances and all four simultaneous matrix returns verified.")
