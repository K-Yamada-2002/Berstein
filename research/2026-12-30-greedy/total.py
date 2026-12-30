"""Closed bands, in units of 10^-18. Interior cut tests only."""
from pathlib import Path

if not __debug__:
    raise SystemExit("use assertions")
H = Path(__file__).resolve().parent
J = 420_000_000_000_000_000
A = 4_127_328_000_000_000_000
B = 4_216_371_000_000_000_000
X = 4_133_355_250_000_000_000
Y = 4_134_048_875_000_000_000


def read(file, factor=1):
    it = file.read_text().splitlines()
    a = [tuple(factor * int(t) for t in line.split()) for line in it[1:]]
    assert int(it[0]) == len(a)
    assert all(A <= l < r <= B for l, r in a)
    assert a == sorted(a)
    return a


def holes(seq):
    u = A
    gaps = []
    for l, r in seq:
        assert u <= l
        if u < l:
            gaps.append((u, l))
        u = r
    assert u == B
    print("open intervals", len(gaps), "length", sum(r-l for l, r in gaps))
    print("longest", max((r-l, l, r) for l, r in gaps))
    return gaps


old = read(H.parent / "2026-12-28-bands/bands.txt", 10**6)
g = holes(old)
assert (X, Y) in g
added = []
for mode in ("normal", "long", "extend", "deep", "exit"):
    part = read(H / (mode + ".txt"))
    added.extend(part)
    print(mode, len(part), sum(r-l for l, r in part))
print("added", len(added), "length", sum(r-l for l, r in added))
g = holes(sorted(old + added))
assert max(r-l for l, r in g) < 10**13
print("longest inside", max((r-l, l, r) for l, r in g if X <= l < r <= Y))
print("total in target", J-sum(r-l for l, r in g), "of", J)
