"""Find the same two histories at a denominator-preserving cut."""
from fractions import Fraction as F
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Run without -O")

SOURCE = Path(__file__).resolve().parent.parent / "2026-12-29-tangencies"
sys.path.insert(0, str(SOURCE))
from contact import Q41, Q43, chart, entrances, g

X, Y = "211222121", "221122111"
U, V = "33", "32"
Z = (10, 0, 1, 10)


def verify(q):
    t = chart(q, marked=True)
    e, _ = entrances(t, q)
    f = t.fwd
    assert (len(e), len(f)) == ((202, 875) if q == Q41 else (38, 4794))
    assert len(t.parts) == 1 and t.main == set(f)
    assert g.reach(f, e[0][0]) == g.reach(g.reverse(f), e[0][0]) == set(f)
    C = (-10, int(10*(q-3)), 0, 10)
    m = {i: t.vertices[i][2] for i in f}
    for i, (b, a) in e:
        assert g.norm(g.mul(g.inv(g.matrix(b)), g.mul(C, g.matrix(a)))) == m[i]
    for i, row in f.items():
        for d, s, j in row:
            D = g.digit(d)
            mat = g.mul(m[i], D) if s else g.mul(g.inv(D), m[i])
            assert g.norm(mat) == m[j]
    start, end = (970, 124) if q == Q41 else (5103, 556)
    assert m[end] == Z and g.det(Z) == 100
    # Find the occurrence from the specified vertex. Stop the two
    # parts when the prescribed histories / futures have been seen.
    def read(i, a, b, exact):
        Q = [(i, "", "", [])]
        for j, x, y, path in Q:
            if x.startswith(a) and y.startswith(b):
                if exact:
                    assert (x, y) == (a, b)
                return dict(left=x, right=y, edges=path, target=j)
            for k, s, l in f[j]:
                u, v = (x+k, y) if s else (x, y+k)
                if not (a.startswith(u) and b.startswith(v)):
                    if exact:
                        continue
                    if not ((a.startswith(u) or u.startswith(a)) and
                            (b.startswith(v) or v.startswith(b))):
                        continue
                assert len(path) < (18 if exact else 16)
                Q.append((l, u, v, path+[(k, s, l)]))
        raise ValueError("missing path")
    before = read(start, X, Y, True)
    assert before["target"] == end
    after = read(end, U, V, False)

    bounds = []
    for w, r in [(X, U), (Y, V)]:
        assert "3" not in w and g.matrix(w)[3] >= 284
        B = g.matrix(w[::-1])
        vals = [1/(3+g.act(B, p)+1/(int(r[1])+s))
                for p in (F(0), F(1)) for s in (F(1, 4), F(4, 5))]
        assert min(vals) > 1/q
        assert max(vals) < 1/q+F(19, 1000)
        bounds.append([str(min(vals)), str(max(vals))])
    return dict(q=str(q), start=start, residual=m[end],
                before=before, after=after, bounds=bounds)


if __name__ == "__main__":
    print(json.dumps([verify(q) for q in (Q41, Q43)], indent=2))
