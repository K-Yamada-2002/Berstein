"""Propose longer stems for heights without a return in the first pass."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from pathlib import Path
import sys

from verify import interval

box = cache(interval)


def heights(a, b, side):
    w = a[::-1]+"3"+b
    return (3+box(w[:i][::-1])[side]+box(w[i+1:])[side]
            for i, t in enumerate(w) if t == "3" and i != len(a))


def starts(q):
    # The proof rechecks all exceptional centers in the final, longer stems.
    ceiling = q-F(1, 10000)
    live = [("", "")]
    for depth in range(1, 10):
        nxt = []
        for (l, r), i, j in product(live, "123", "123"):
            u, v = l+i, r+j
            if u > v:
                continue
            a, b = box(u)
            c, d = box(v)
            if 3+a+c < q < 3+b+d and all(x <= ceiling for x in heights(u, v, 0)):
                nxt.append((u, v))
        live = nxt
        if len(live) > 4000:
            raise RuntimeError("prefix budget")
        good = [(u, v) for u, v in live if u[-1] != "3" and v[-1] != "3"
                and all(x < ceiling for x in heights(u, v, 1))]
        if len(good) >= 2 or depth == 9:
            yield from good[:40]



if __name__ == "__main__":
    first = {F(line.split()[0]) for line in Path(sys.argv[1]).read_text().splitlines()}
    goals = {F(p, n) for n in range(1, 101) for p in range(4*n, 5*n)
             if 41*n <= 10*p and 25*p <= 113*n}
    for q in sorted(goals-first):
        for u, v in starts(q):
            print(q.numerator, q.denominator, u, v)
