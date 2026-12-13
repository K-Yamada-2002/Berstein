"""Build the precise rational charts and integer cuts for the deletion test."""
from decimal import Decimal, getcontext
from fractions import Fraction as Q
from itertools import product
import sys

BANS = "131", "32313", "31323"
PREFIXES = {w[:i] for w in BANS for i in range(len(w))}


def state(w):
    return max((s for s in PREFIXES if w.endswith(s)), key=len), w[-2:]


def legal(w):
    return all(b not in w for b in BANS)


def transitions():
    # The last four digits determine both components and every legal next digit.
    words = ["".join(seq) for n in range(2, 6) for seq in product("123", repeat=n)]
    keys = sorted({state(w) for w in words if legal(w)})
    edges = [None]*len(keys)
    for w in words:
        if legal(w):
            row = [keys.index(state(w+d)) if legal(w+d) else -1 for d in "123"]
            i = keys.index(state(w))
            assert edges[i] is None or edges[i] == row
            edges[i] = row
    assert len(keys) == 13
    return edges


def bounds(edges, reverse):
    intervals = [(Q(1, 4), Q(4, 5)) for _ in edges]
    for _ in range(30):
        nxt = [(Q(1), Q(0)) for _ in edges]
        for i, row in enumerate(edges):
            for d, j in enumerate(row, 1):
                if j < 0:
                    continue
                l, k = (j, i) if reverse else (i, j)
                lo, hi = nxt[l]
                a, b = intervals[k]
                nxt[l] = min(lo, 1/(d+b)), max(hi, 1/(d+a))
        intervals = nxt
    return intervals


def generate(pilot):
    edges = transitions()
    scale = 65536 if pilot else 4096
    print(len(edges))
    for row, (l, h), (a, b) in zip(edges, bounds(edges, False), bounds(edges, True)):
        r = (a+b)/2
        terms = (2+r*(l+h))/(h-l), -(h+l+2*r*l*h)/(h-l), r, 1
        A, B, C, D = (round(z*scale) for z in terms)
        radius = max(abs((C-q*D)/(A-q*B)) for q in (a, b))
        print(A, B, C, D, *row, round(10**7*radius)+1)
    if pilot:
        return
    getcontext().prec = 50
    print(26)
    for k in range(27):
        print(round(2**21/(1+(-Decimal("0.098")*k).exp())))


if __name__ == "__main__":
    assert sys.argv[1:] in ([], ["--pilot"])
    generate(bool(sys.argv[1:]))
