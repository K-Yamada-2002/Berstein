"""Small exact checks of the lattice and integer-height formulas."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("use assertions")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent /
                       "2026-12-30-overhang"))
from models import Tails, words


def transfer_graphs():
    for name in ("cp35", "nine"):
        graph = Tails(name)
        assert all("3" in w for w in words(name))
        start = graph.start
        for _ in range(graph.memory):
            start = graph.edges[start][1]
            assert start >= 0
        assert graph.edges[start][1] == start

        def reach(reverse):
            seen = {start}
            while True:
                extension = {i if reverse else j
                             for i, row in enumerate(graph.edges) for j in row
                             if j >= 0 and (j if reverse else i) in seen}
                if extension <= seen:
                    return seen
                seen.update(extension)

        fwd = reach(False)
        assert fwd <= reach(True)
        # Verify directly at every reached binary vertex.
        pending = {start}
        done = set()
        while pending:
            v = pending.pop()
            done.add(v)
            for j in graph.edges[v][:2]:
                assert j >= 0
                if j not in done:
                    pending.add(j)
        print(name, "states", graph.n, "component", len(fwd),
              "root", start, "binary", len(done))


def columns(depth):
    # The pair (a,b) in each row of B_{2W} contributes a+b to B_{2W1}e_2.
    def visit(w, a, b, c, d):
        if len(w) == depth:
            yield w, a+b, c+d
        else:
            for i in (1, 2):
                yield from visit(w + str(i), b, a+i*b, d, c+i*d)

    yield from visit("", 0, 1, 1, 2)


def lines(m):
    # Unit classes of unimodular pairs mod m.
    unit = [i for i in range(m) if gcd(m, i) == 1]
    table = {}
    size = 0
    for i in range(m):
        for j in range(m):
            if (i, j) not in table and gcd(m, i, j) == 1:
                for a in unit:
                    table[i*a % m, j*a % m] = size
                size += 1
    assert len(table) == size*len(unit)
    return table, size


def orbits():
    tables = {}
    reached = {}
    count = 0
    for m in range(2, 101):
        table, n = lines(m)
        tables[m] = table
        reached[m] = [None]*n
        count += n
    missing = set(tables)
    last = 0
    for depth in range(0, 19, 2):
        for w, i, j in columns(depth):
            assert gcd(i, j) == 1
            for m in list(missing):
                a = tables[m][i % m, j % m]
                if reached[m][a] is None:
                    reached[m][a] = w
                    last = depth
                    if None not in reached[m]:
                        missing.remove(m)
            if not missing:
                break
        if not missing:
            break
    print("det 2..100, lines", count, "missing", len(missing),
          "largest first even length", last)
    assert not missing
    for p, q in ((1, 10), (1, 5), (3, 10), (2, 5), (1, 2)):
        m = q*q
        # q (1 p/q ; 0 1) Z^2 = <(q,0),(p,q)>.
        w = reached[m][tables[m][p, q]]
        i, j = 0, 1
        for b in reversed("2" + w + "1"):
            i, j = j, i+int(b)*j
        assert j % q == 0 and (i-p*(j//q)) % q == 0
        print("4+" + str(F(p, q)), "2" + w + "1", i, j)


def evaluate(digits, z):
    for b in reversed(digits):
        z = 1/(int(b)+z)
    return z


def inequalities():
    for a in range(4, 101):
        zmax = evaluate([a-2, 1], F(a+1, a+2))
        assert F(1, 2)/(F(1, 2)+1/zmax)+F(1, 2000*a) < F(1, a+2)
    # On the four-letter invariant hull order all 2-digit continuations.
    for n in range(1, 6):
        for code in range(4**n):
            w = [1+code//4**i % 4 for i in range(n)]
            ll = []
            for i in (1, 2):
                for j in (1, 2):
                    endpoints = sorted(evaluate(w+[i, j], z)
                                       for z in (F(1, 5), F(5, 6)))
                    ll.append((*endpoints, i))
            ll.sort()
            assert ll[0][2] == ll[1][2] != ll[2][2] == ll[3][2]
            for x, y in zip(ll, ll[1:]):
                assert x[1] < y[0]
                u, v = x[1], y[0]
                assert (evaluate([2], u)+evaluate([1, 1], v)-1
                        == (v-u)/((2+u)*(2+v)))
    print("vertical test A=4..100 and integer marks (1364 words) OK")


if __name__ == "__main__":
    orbits()
    inequalities()
    transfer_graphs()
