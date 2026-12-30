"""Test the reflection signs on the fifteen recorded left-endpoint examples."""
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("run with assertions")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-28-conjugates"))
from examples import LEFT, arm


def shift(p, q):
    # Rotation of p equal to the reverse of q.
    return (p*2).find(q[::-1]) if len(p) == len(q) else -1


def signs(head, p):
    assert len(p) % 2 == 0 and (p*2).find(p,1) == len(p)
    k = shift(p,p)
    assert k >= 0 and k % 2 == 1
    return k, 1 if arm(head,p)[1] > 0 else -1


assert len(LEFT) == 15
for name, (_, u, p, v, q) in LEFT.items():
    k, s = signs(u,p)
    j, t = signs(v,q)
    h = shift(p,q)
    if name == "rank1":
        assert s == t == 1
    else:
        assert s == t == -1
        if h >= 0:
            assert (len(u)+len(v)+h) % 2 == 1
        if len(p) == len(q) and q in p*2:
            assert (len(u)+len(v)+(p*2).index(q)) % 2 == 0
    print(name,k,j,h,s,t)
