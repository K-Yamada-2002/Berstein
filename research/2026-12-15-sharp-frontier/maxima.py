"""Exact ordinary maxima for every one-pair cut reaching the #86 floor."""
from collections import defaultdict
from fractions import Fraction as Q
from heapq import heappop, heappush
import json

from cuts import BASE17, WITNESSES, STEPS, common, factors, legal, sample, selective

FLOOR = Q("4.343891466596")
SCALE = 10**18


def maximal(w):
    raw = BASE17 | {w, w[::-1]}
    bans = {b for b in raw if not any(c in b for c in raw if c != b)}
    m = max(map(len, bans))-1
    prefixes = {b[:i] for b in bans for i in range(len(b))}

    def ctx(s):
        return max((p for p in prefixes if s.endswith(p)), key=len)

    live = prefixes
    while True:
        new = {s for s in live if any(legal(s+d, bans) and ctx(s+d) in live for d in "123")}
        if live == new:
            break
        live = new

    def arm(u):
        # The maximizing legal continuation is periodic once both suffix
        # state and parity repeat. Move the period boundary as far left as possible.
        seen = {}
        while (key := (ctx(u), len(u) % 2)) not in seen:
            seen[key] = len(u)
            order = "321" if len(u) % 2 else "123"
            u += next(d for d in order if legal(u+d, bans) and ctx(u+d) in live)
        i = seen[key]
        s, t = u[:i], u[i:]
        while s and s[-1] == t[-1]:
            s, t = s[:-1], t[-1]+t[:-1]
        return s, t

    box = selective.cylinder
    todo = []
    for k in (1, 2, 3):
        if legal(str(k), bans):
            heappush(todo, (-(k+2*box("")[1]), k, "", ""))
    best, visits, leaves = 0, 0, []
    while todo:
        neg, k, u, v = heappop(todo)
        if -neg < best:
            break
        visits += 1
        if len(u) == len(v) == m:
            if ctx(u) not in live or ctx(v) not in live:
                continue
            pair = tuple(sorted((arm(u), arm(v))))
            x, y = [(s+t*80)[:70] for s, t in pair]
            assert legal(x[::-1]+str(k)+y, raw)
            lo, hi = (k+box(x)[j]+box(y)[j] for j in (0, 1))
            leaves.append((hi, k, pair))
            best = max(best, lo)
            continue
        for d in "123":
            a, b = (u+d, v) if len(u) <= len(v) else (u, v+d)
            if legal(a[::-1]+str(k)+b, bans):
                hi = k+box(a)[1]+box(b)[1]
                if hi >= best:
                    heappush(todo, (-hi, k, a, b))
    # Overlapping enclosures cannot identify a tie. Require literal equality
    # of the center digit and both infinite descriptions up to exchange.
    winners = {(k, pair) for hi, k, pair in leaves if hi >= best}
    assert len(winners) == 1 and best > 0
    upper = max(hi for hi, k, pair in leaves)
    n = int(best*SCALE)
    assert Q(n, SCALE) < best <= upper < Q(n+1, SCALE) < FLOOR
    return n, winners.pop(), visits


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    box = selective.cylinder
    assert all(box("")[0] <= 1/(d+t) <= box("")[1] for d in (1, 2, 3) for t in box(""))
    assert box("1")[0] > box("2")[1] and box("2")[0] > box("3")[1]
    words = []
    for u, v, d in WITNESSES:
        assert 3+box(u)[0]+box(v)[0] > FLOOR
        words.append(sample((u, v), d, BASE17))
    candidates = common(words)
    longest = "1111113121113122"
    assert candidates == set.union(*(factors(longest, n) for n in range(1, len(longest)+1)))
    groups = defaultdict(list)
    nodes = 0
    for cut in sorted(candidates):
        n, pair, visits = maximal(cut)
        groups[n, pair].append(cut)
        nodes += visits
    assert len({n for n, _ in groups}) == len(groups)
    rows = []
    for (n, (k, pair)), cuts in sorted(groups.items(), reverse=True):
        rows.append(dict(decimal_floor=f"{n//SCALE}.{n%SCALE:018d}", digit=k,
                         arms=pair, count=len(cuts), cuts=cuts))
    assert [r["decimal_floor"] for r in rows[1:4]] == [s[2] for s in STEPS]
    assert rows[0]["decimal_floor"] == "4.343891464532065089"
    print(json.dumps(dict(maximal_cut=longest, classes=len(candidates), distinct=len(rows),
                          nodes=nodes, levels=rows), indent=2))


if __name__ == "__main__":
    main()
