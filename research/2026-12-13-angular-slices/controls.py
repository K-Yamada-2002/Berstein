"""Finite regression tests for the identities and rejection of faulty tables."""
from fractions import Fraction as Q
import json
from pathlib import Path
import tempfile

import length
import memory
import returns as proof


def fraction(word, tail):
    for digit in reversed(word):
        tail = 1/(int(digit)+tail)
    return tail


def seeds():
    for n in (34, 35):
        for line in (proof.HERE/f"{n}.txt").read_text().splitlines():
            yield 11, *line.split()
    layers = []
    data = iter((proof.HERE/"layers.txt").read_text().splitlines())
    for header in data:
        size = int(header.split()[1])
        layers.append([next(data).split() for _ in range(size)])
    # Exercise every individual pair, with a sample of possible joins.
    for i in range(max(map(len, layers))):
        u, v = zip(*(layer[i % len(layer)] for layer in layers[::-1]))
        yield 14, "".join(u), "".join(v)


def identities():
    count = 0
    for k, u, v in seeds():
        _, _, c0, d0 = proof.paired["matrix"]("11"+v)
        # 3(c beta+d) = 3(d-c)+2c sqrt(6).
        initial = (3*(d0-c0), 2*c0)
        for n in (0, 1, 15):
            left = "11"+u+"2111"*n
            right = "11"+v+"1112"*n
            assert proof.paired["legal"](left) and proof.paired["legal"](right)
            _, _, c, d = proof.paired["matrix"](right)
            assert memory.mul(initial, memory.power(n)) == (3*(d-c), 2*c)
            t = Q(d-2*c, d-c)
            assert abs(proof.UNIT*t-proof.P) <= proof.WINDOWS[k][2]
            for x, y in ((Q(1, 4), Q(4, 5)), (Q(4, 5), Q(1, 4)), (Q(5, 9), Q(3, 7))):
                direct = 3+fraction(left, x)+fraction(right, y)
                Y = fraction("11", y)
                Z = Q(6, 5)-fraction("11", x)
                assert direct == Q(21, 5)+(Y/(1-t*Y)-Z/(1-t*Z))/(d-c)**2
                count += 1
    return count


def comparison_paths():
    # Compute signed forms directly from unpruned prefix matrices.
    ops = proof.paired["old"]
    raw = [("", "")]
    table = {length.ROOT: [((0, 0), (length.SCALE, 0))*2]}
    count = 0
    for depth in range(13):
        later = []
        expected = {}
        for u, v in raw:
            lo, hi = memory.fiber["bounds"](u)
            x, y = memory.fiber["bounds"](v)
            if not lo+x <= Q(6, 5) <= hi+y:
                continue
            m = ops["matrix"](u)
            a, b, c, d = ops["matrix"](v)
            t = ops["mul"]((d, -b, -c, a), ops["mul"](length.ROOT, m))
            expected.setdefault(t, set()).add(m[2:]+(c, d))
            count += 1
            left = abs(t[2]+2*t[3]) < 10
            for i in "123":
                later.append((u+i, v) if left else (u, v+i))
        assert table.keys() == expected.keys()
        for t in expected:
            actual = {tuple(a//length.SCALE for a, b in row) for row in table[t]}
            assert all(b == 0 and a % length.SCALE == 0 for r in table[t] for a, b in r)
            assert actual <= expected[t]
            assert all(any(all(x <= y for x, y in zip(r, s)) for r in actual)
                       for s in expected[t])
        raw = later
        table = length.advance(table, 1)
    return count


def require_rejection(check):
    try:
        check()
    except AssertionError:
        return
    raise RuntimeError("Invalid input accepted")


def reject():
    # Use private copies. Remove one seed without changing the input count.
    old = proof.HERE
    with tempfile.TemporaryDirectory() as tmp:
        lines = (old/"34.txt").read_text().splitlines()
        lines[6] = lines[7]
        proof.HERE = Path(tmp)
        try:
            (proof.HERE/"34.txt").write_text("\n".join(lines)+"\n")
            require_rejection(lambda: proof.direct(34, Q(58, 10**27)))
        finally:
            proof.HERE = old

    start, family = length.certificate()
    length.check(start, family)
    t = (-3, 4, 4, 3)
    family[t].remove(length.eigen("2111", 182)+length.eigen("1112", 202))
    require_rejection(lambda: length.check(start, family))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    reject()
    print(json.dumps(dict(negative_controls=2, identities=identities(),
                          comparisons=comparison_paths())))
