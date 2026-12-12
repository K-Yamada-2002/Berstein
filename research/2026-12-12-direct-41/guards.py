"""Check the two candidate guards independently of any table."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json
import sys

J = (Q("0.2637"), Q("0.7914"))
for digit in (1, 2, 3):
    assert all(J[0] <= 1/(digit+x) <= J[1] for x in J)
assert 2+2*J[1] < Q("3.6")


def words(n):
    return map("".join, product("123", repeat=n))


@lru_cache(None)
def upper(word):
    x = J[len(word) % 2 == 0]
    for digit in word[::-1]:
        x = 1/(int(digit)+x)
    return x


def check(bans, radius):
    assert set(bans) == {w[::-1] for w in bans}
    assert max(map(len, bans)) <= radius+2

    def legal(w):
        return not any(v in w for v in bans)

    sides = list(words(radius))
    windows = [upper(l)+3+upper(r) for l, r in product(sides, repeat=2)
               if legal(l[::-1]+"3"+r)]
    cap = max(windows)
    assert cap < Q("4.0999")
    # Find a legal path from each permitted ending into a long 2 separator.
    memory = max(map(len, bans))-1
    pads = [""]+list(words(1))+list(words(2))+list(words(3))
    lengths = []
    for suffix in words(memory):
        if legal(suffix):
            candidates = [p for p in pads if legal(suffix+p+"2"*memory)]
            assert candidates, suffix
            lengths.append(len(candidates[0]))
    print(len(bans), "bans, radius", radius, "windows", len(windows),
          "cap", cap, "max pad", max(lengths))


with open(sys.argv[1]) as f:
    bans = json.load(f)["forbidden"]
check(bans, {5: 2, 9: 5}[len(bans)])
