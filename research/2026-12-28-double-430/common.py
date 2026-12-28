"""Exact finite parts of the two arguments at 41/10 and 43/10."""
from fractions import Fraction as F
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-28-double"))
import pair as g
import check as prior
from endpoints import MINUS as A41, equal, prefix
sys.path.pop(0)

CAP = F("4.3000523")
RULES = frozenset((HERE.parent / "2026-12-25-fiber-430" / "necessary.bans").read_text().split())
assert len(RULES) == 137 and RULES == {s[::-1] for s in RULES}
assert all(g.peak(w)[0] > F(43, 10) for w in RULES)

A43 = (("12113312", "1111111331211211231213113212"),
       ("112111121311312123121112112", "3121311321211111113312112112"))
B43 = (("1211311111113", "3121121123121311321211111113"),
       ("112112313311211132111231", "2131132121111111331211211231"))
assert all(g.matrix(v)[0]+g.matrix(v)[3] == 182886098
           and g.det(g.matrix(v)) == 1 for _, v in A43+B43)


def chart(q, marked=False, cap=None):
    assert q in (F(41, 10), F(43, 10))
    n = int((q-3)*10)
    return g.Chart(q if cap is None else cap, marked=marked,
                   factors=g.FULL if n == 11 else RULES, numerator=n, limit=25000)


def same(z, w):
    return (all(equal(x, y) for x, y in zip(z, w)) or
            all(equal(x, y) for x, y in zip(z[::-1], w)))


def interval(z):
    assert len(z) == 2
    a, b = (g.hull(prefix(w, 140)) for w in z)
    return 3+a[0]+b[0], 3+a[1]+b[1]


def enclosure(lo, hi, places=40):
    scale = 10**places
    k = int(lo*scale)
    assert 0 <= k < lo*scale < hi*scale < k+1
    return f"{k//scale}.{k%scale:0{places}d}"


def report(z):
    return dict(words=z, floor=enclosure(*interval(z)))


def check_core(core, marked):
    mapping = {i: core.ids[marked.vertices[i]] for i in marked.fwd}
    assert len(marked.parts) == 1
    assert len(mapping) == len(core.main) and set(mapping.values()) == core.main
    for i, row in marked.fwd.items():
        assert sorted((k,s,mapping[j]) for k,s,j in row) == sorted(core.fwd[mapping[i]])
