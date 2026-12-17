"""Check the two gap endpoints directly in Q(sqrt(10)), in absolute height."""
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-16-periodic-edges"))
from edges import S, bounds, cf, choices, ctx, end, legal, plus, states


def extremum(w, small):
    assert legal(w)
    return cf(w, end(ctx(w), small == (len(w) % 2 == 0)))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    states()
    record = json.loads((HERE / "inner.json").read_text())
    gap = record["literal"]["gap_heights"]
    mid = (Q(gap[0][1])+Q(gap[1][0]))*S/2
    todo = [tuple(record["pair"])]
    left, right = [], []
    while todo:
        pair = todo.pop()
        lo, hi = [plus((3, 0), plus(*(extremum(w, small) for w in pair)))
                  for small in (True, False)]
        if bounds(hi)[1] < mid:
            left.append((hi, pair))
        elif bounds(lo)[0] > mid:
            right.append((lo, pair))
        else:
            # Use shorter total word length, independent of projected widths.
            assert max(map(len, pair)) < 60
            i = int(len(pair[1]) < len(pair[0]))
            for d in choices(ctx(pair[i]), False):
                child = list(pair)
                child[i] += d
                todo.append(tuple(child))
    result = []
    for j, (group, op) in enumerate(((left, max), (right, min))):
        point, pair = op(group, key=lambda p: bounds(p[0])[0])
        a, b = bounds(point)
        for other, _ in group:
            if other != point:
                assert bounds(other)[1] < a if j == 0 else bounds(other)[0] > b
        assert Q(gap[j][0])*S <= a <= b <= Q(gap[j][1])*S
        result.append(dict(leaves=len(group), pair=pair, coefficients=list(map(str, point))))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
