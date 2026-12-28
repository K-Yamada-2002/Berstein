"""Moving ceiling, with one parity lower. No floating-point decisions."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-28-locks"))
from cycles import D, DIGITS, J, components, hull, improve

LO = (41*D)//10
HI = (4312*D+999)//1000
EPS = D//10000
PAD = "3"*18
REST = 3*D + J[1] + hull(PAD)[1]


def variants(n):
    return {d: tuple(d+"".join(u) for u in product(DIGITS, repeat=n))
            for d in DIGITS}


def borders(w, t, d, trials):
    """t is phase at d. A is 0, B is 1."""
    v = w+d
    low = 0
    for j, a in enumerate(v):
        if a == "3":
            m = 3*D + hull(v[:j][::-1])[0] + hull(v[j+1:])[0]
            if (len(w)-j+t) % 2 == 0:
                m += EPS
            low = max(low, m)
    lo, hi = hull(w)
    high = 5*D
    if hi-lo >= EPS:
        return low, high
    for e in improve(d, t):
        for v in trials[e]:
            u = v+PAD
            h = REST
            for j, a in enumerate(v):
                if a == "3":
                    h = max(h, 3*D + hull((w+u[:j])[::-1])[1] + hull(u[j+1:])[1])
            for j, a in enumerate(w):
                if a != "3" or (len(w)-j+t) % 2:
                    continue
                r = w[j+1:]
                right = hull(r+u)[1]
                if right-hull(r+d)[0] >= EPS:
                    h = max(h, 3*D + hull(w[:j][::-1])[1] + right)
            high = min(high, h)
    return low, high


def internal(edges):
    vertices = ({(i, z[:-1]) for i, z in edges} |
                {(1-i, z[1:]) for i, z in edges})
    cc = components(vertices, edges)
    keep = {(i, z): p for (i, z), p in edges.items()
            if cc[i, z[:-1]] == cc[1-i, z[1:]]}
    return keep, cc


def sweep():
    trials = variants(1)
    words = {(t, d): (LO, HI) for t in (0, 1) for d in DIGITS}
    for k in range(1, 33):
        edges = {}
        for (t, w), (l, h) in words.items():
            for d in DIGITS:
                nx = 1-t, w[1:]+d
                if nx not in words:
                    continue
                x, y = words[nx]
                l0, h0 = max(l, x), min(h, y)
                if l0 > h0:
                    continue
                i, j = borders(w, (t+k) % 2, d, trials)
                a, b = max(i, l0), min(j, h0)
                if a <= b:
                    edges[t, w+d] = a, b
        words, _ = internal(edges)
        print(k, len(edges), len(words), flush=True)
    return words


def refine(words):
    saved = {}
    for n in (2, 3):
        words, cc = internal(words)
        groups = defaultdict(set)
        for i, z in words:
            groups[cc[i, z[:-1]]].add((i, z))
        edges = {}
        trials = variants(n)
        for group in groups.values():
            if len(group) == len({(i, z[:-1]) for i, z in group}):
                saved.update((p, words[p]) for p in group)
                continue
            for i, z in group:
                l, h = words[i, z]
                x, y = borders(z[:-1], (i+len(z)-1) % 2, z[-1], trials)
                if max(l, x) <= min(h, y):
                    edges[i, z] = max(l, x), min(h, y)
        words, _ = internal(edges)
        print("refine", n, len(saved), len(words))
    assert not (saved.keys() & words.keys())
    saved.update(words)
    return saved


def extract(words):
    out = {}
    for i, z in words:
        assert (i, z[:-1]) not in out
        out[i, z[:-1]] = z
    assert {(1-i, z[1:]) for i, z in words} == set(out)
    seen = set()
    table = {}
    discarded = 0
    for i, v in sorted(out):
        if (i, v) in seen:
            continue
        w = []
        lo, hi = LO, HI
        t, x = i, v
        while (t, x) not in seen:
            seen.add((t, x))
            w.append(x[0])
            z = out[t, x]
            a, b = words[t, z]
            lo, hi = max(lo, a), min(hi, b)
            t, x = 1-t, z[1:]
        assert (i, v) == (t, x) and i == 0
        if lo <= hi:
            p = "".join(w)
            assert p not in table and len(p) % 2 == 0
            table[p] = lo, hi
        else:
            discarded += 1
    print("cycles of disjoint intervals removed", discarded)
    return table


def matrix(w):
    a, b, c, d = 1, 0, 0, 1
    for j in map(int, w):
        a, b, c, d = b, a+j*b, d, c+j*d
    return a, b, c, d


def heights(p):
    a, b, c, d = matrix(p)
    assert a*d-b*c == 1
    den = [matrix(p[i:]+p[:i])[1] for i in range(len(p))]
    return (a+d)**2-4, min(den[::2]), min(den[1::2])


def serialize(table):
    return "".join(f"{p} {a} {b}\n" for p, (a, b) in sorted(table.items()))


if __name__ == "__main__":
    assert __debug__ and REST < LO
    result = extract(refine(sweep()))
    assert len(result) == 334
    ties = []
    for p in result:
        delta, A, B = heights(p)
        assert A <= B
        if A == B:
            ties.append(p)
    print("periods", len(result), sum(map(len, result)), max(map(len, result)))
    print("equal parity maxima", sorted(ties))
    data = serialize(result)
    if sys.argv[1:] == ["--print"]:
        sys.stdout.write(data)
    else:
        assert not sys.argv[1:]
        assert data == Path(__file__).with_name("periods.txt").read_text()
        print("table matches")
