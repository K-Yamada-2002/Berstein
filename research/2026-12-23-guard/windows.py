"""Independent exact upper bounds. Words on each arm are read outwards."""
from fractions import Fraction as F
from functools import lru_cache
import json
from pathlib import Path

base = Path(__file__).resolve().parent.parent / "2026-12-20-width"
cfg = json.loads((base / "hazel.json").read_text())
bans = set(cfg["bans"])


@lru_cache(None)
def bounds(word):
    if not word:
        return F(1, 4), F(4, 5)
    a, b = bounds(word[1:])
    return 1/(int(word[0])+b), 1/(int(word[0])+a)


def legal(w):
    return all(b not in w for b in bans)


def check(length, threshold):
    # The first entrance guarantees absence of this block on both arms.
    block = ("2313"*length)[:length]
    assert length > 5 and threshold > F(18,5)
    assert {w[::-1] for w in bans} == bans
    radius = length + 14
    calls = 0
    worst = F(18,5)

    def visit(left, right, offset, known):
        nonlocal calls, worst
        calls += 1
        u = 3 + bounds(left)[1] + bounds(right)[1]
        if u <= threshold:
            worst = max(worst, u)
            return
        assert len(left) < radius or len(right) < radius, (left, right, u)
        extend_left = len(left) <= len(right)
        pos = offset - len(left) - 1 if extend_left else offset + len(right) + 1
        for d in known.get(pos, "321" if (len(left) if extend_left else len(right)) % 2 else "123"):
            x, y = (left+d, right) if extend_left else (left, right+d)
            # On the same arm as the rival, the entire word is read
            # outwards, including the part between rival and marker.
            if block in x[:offset-1][::-1]+"3"+y:
                continue
            # offset is the distance from the marker to the tested 3.
            if len(x) >= offset:
                if not (legal(x[offset:]) and legal(x[:offset-1][::-1]+"3"+y)):
                    continue
            elif not legal(x[::-1]+"3"+y):
                continue
            visit(x, y, offset, known)

    # Ordinary windows, then all offsets for which the marker can intrude.
    visit("", "", radius+1, {})
    near = 0
    for pair in cfg["roots"][:1]:
        for inward, outward in (pair, pair[::-1]):
            assert len(outward) <= 9
            known = dict(enumerate("3"+outward))
            known.update({-i:d for i,d in enumerate(inward,1)})
            for k in range(1,radius+1):
                near += 1
                if known.get(k,"3") == "3":
                    visit("", "", k, known)
    return dict(block=block, radius=radius, near=near, calls=calls,
                ceiling=str(threshold), largest_bound=str(worst))


def obstruction():
    x = "3132313231333132313231323132313211"
    y = "1211231323132313231323121311331323"
    word = "111111"+"2"*9+x+"3"+y+"2"*9
    assert legal(word) and "2313"*5 not in word
    other = "1231"+"2"*9
    assert legal(other) and "2313"*5 not in other
    lower = 3+bounds(x[::-1])[0]+bounds(y)[0]
    assert lower > F("4.31189978244994313001117319")
    return dict(x=x,y=y,lower=str(lower))
