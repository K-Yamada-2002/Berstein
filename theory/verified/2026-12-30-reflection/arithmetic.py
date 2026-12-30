"""Necessary restrictions for rational right endpoints with one low parity."""
from math import isqrt
from pathlib import Path

from cycles_parity import D, DIGITS, EPS, PAD, REST, heights, hull, improve

EXITS = {
    "111131": (2, "23132313231"),
    "111131121131": (8, "23132213232"),
    "111231213223313211133132": (6, "33132111232"),
    "122132333132": (2, "33132123112"),
    "12233132": (3, "2132213221"),
    "13313231": (1, "2132312132"),
    "21323133": (0, "33132312331"),
}


def reverse(p):
    r = p[0]+p[:0:-1]
    return min(r[i:]+r[:i] for i in range(0, len(p), 2))


def obstruct(delta):
    n = delta//(delta & -delta)
    if n % 4 == 3:
        return True
    j = 3
    while j*j <= n and j <= 400000:
        e = 0
        while n % j == 0:
            e += 1
            n //= j
        if e % 2 and j % 4 == 3:
            return True
        j += 2
    return n % 4 == 3


def past(p, i):
    return (p*(44//len(p)+1)+p[:i])[-40-i % 2:]


def cost(p):
    i, u = EXITS[p]
    assert u[0] in improve(p[i], i % 2)
    w = past(p, i)
    assert hull(w)[1]-hull(w)[0] < EPS
    z = w+u+PAD
    high = REST
    for j, a in enumerate(w+u):
        if a == "3" and (j >= len(w) or j % 2 == 0):
            if j < len(w):
                a0, b0 = hull(w[j+1:])
                if b0-a0 < EPS:
                    continue
            high = max(high, 3*D+hull(z[:j][::-1])[1]+hull(z[j+1:])[1])
    return high


def inward_possible(outward, cap):
    """Tests the first change on reading a periodic arm back toward 0."""
    v = reverse(outward)
    stack = [(past(v, i), e) for i, d in enumerate(v)
             for e in improve(d, i % 2)]
    while stack:
        w, s = stack.pop()
        z = w+s
        if any(a == "3" and
               3*D+hull(z[:i][::-1])[0]+hull(z[i+1:])[0]+(0 if i % 2 else EPS) > cap
               for i, a in enumerate(z)):
            continue
        if len(s) == 8:
            return True
        stack.extend((w, s+d) for d in DIGITS)
    return False


def main():
    assert __debug__
    rows = Path(__file__).with_name("periods.txt").read_text().splitlines()
    table = {p: (int(a), int(b)) for p, a, b in map(str.split, rows)}
    assert len(table) == 334
    rev = {p: reverse(p) for p in table}
    assert len(set(table) | set(rev.values())) == 409
    assert len({min(p, rev[p]) for p in table}) == 306
    info = {p: heights(p) for p in table}
    # Same quadratic field with overlapping necessary ceiling intervals.
    pairs = []
    for p, (l, h) in table.items():
        for r, (x, y) in table.items():
            if max(l, x) > min(h, y):
                continue
            n = info[p][0]*info[r][0]
            if isqrt(n)**2 == n:
                assert r in (p, rev[p])
                pairs.append((p, r))
    print("same field with overlap", len(pairs))
    survives = []
    tests = 0
    for p, (lo, hi) in sorted(table.items()):
        delta, A, B = info[p]
        if obstruct(delta):
            continue
        tests += 1
        lo = max(lo, isqrt(delta*D*D)//A+EPS)
        if p in EXITS:
            hi = min(hi, cost(p))
        if lo > hi:
            continue
        for s in sorted({p, rev[p]}):
            if inward_possible(s, hi):
                assert s == p and rev[p] not in table
                survives.append(p)
                print(p, delta, (10**12*lo)//D, (10**12*hi+D-1)//D)
    print("after norm test", tests)
    assert survives == ["122132333132", "12233132", "13313231", "21323133"]


if __name__ == "__main__":
    main()
