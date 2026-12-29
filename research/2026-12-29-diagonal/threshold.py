"""Test the two-thirds moment threshold for the three witness languages."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

if not __debug__:
    raise SystemExit("Assertions required")

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent / "2026-12-28-rational-variation"))
from polynomial import test


def graph(bans):
    labels = sorted({""} | {w[:j] for w in bans for j in range(1,len(w))})
    assert all(w not in a for a in labels for w in bans)
    def advance(word):
        if any(word.endswith(w) for w in bans):
            return -1
        return labels.index(max((u for u in labels if word.endswith(u)),key=len))
    rows = [[advance(u+d) for d in "123"] for u in labels]
    live = set(range(len(rows)))
    while True:
        nxt = {j for i in live for j in rows[i] if j>=0}
        nxt &= {i for i in live if any(j in live for j in rows[i])}
        assert nxt<=live
        if live==nxt:
            break
        live=nxt
    for i in live:
        seen = {i}
        todo = [i]
        for u in todo:
            for v in rows[u]:
                if v in live and v not in seen:
                    seen.add(v)
                    todo.append(v)
        assert seen==live
    ids = {v:i for i,v in enumerate(sorted(live))}
    hub = advance("2"*max(map(len,bans)))
    assert hub in live and rows[hub][1]==hub
    return [[ids.get(j,-1) for j in rows[i]] for i in ids], ids[hub]


def bound(bans, sign):
    rows,hub = graph(bans)
    return dict(bans=bans, hub=hub, proof=test(rows,F(2,3),sign,10,78))


if __name__=="__main__":
    one = ["131"]
    low = "131 2132 2312 2313 3132".split()
    base = "131 21322 21323 2313 123121".split()
    base = sorted(set(base+[w[::-1] for w in base]))
    print(json.dumps(dict(one=bound(one,1), low=bound(low,-1),
                          nine=bound(base,-1)), indent=2,sort_keys=True))
