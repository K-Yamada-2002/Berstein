"""Exact return covers. Floating point is confined to the optional search."""
from fractions import Fraction as Q
import json
from math import isqrt
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
paired = runpy.run_path(str(HERE.parent/"2026-12-13-projective-search"/"scale.py"))
matched = paired["matched"]
UNIT = 2**48
P = 109107459634934
ANCHOR = Q(P, UNIT)
WINDOWS = {11: (233624230669, 267401227876, 15000),
           14: (236420980436, 236440180436, 5000)}
SIZE = 10**40
S = isqrt(6*SIZE**2)
S0, S1 = Q(S, SIZE), Q(S+1, SIZE)
R0, R1 = 49+20*S0, 49+20*S1
B0, B1 = (2*S0-3)/3, (2*S1-3)/3
DEN0, DEN1 = 2+B0-ANCHOR*(1+B0), 2+B1-ANCHOR*(1+B1)
ANGLE = Q("0.37979589711327124")
T = 10**18
TOP = -int(-R1*T//1)


def box(width):
    if width == 0:
        return (Q(1, 2),)*2
    return ANGLE-width, ANGLE+width


def theta(r):
    return (1-2*r)/(1-r)


def terminals(k):
    rad = WINDOWS[k][2]
    # Invert t = (1-2r)/(1-r), which is decreasing.
    return tuple(Q(UNIT-i, 2*UNIT-i) for i in (P+rad, P-rad))


def initial_checks():
    assert 0 < S0 < S1 and S0**2 < 6 < S1**2
    assert (1+B0)/DEN1 > Q("0.816") and (1+B1)/DEN0 < Q("0.817")
    assert paired["J"] == (4, 3, 3, -4)
    assert paired["matrix"]("11") == (1, 1, 1, 2)
    for start in (False, True):
        assert matched("2111", "1112", start) == (2, 5, 3, 8)
    for k, (l, h, rad) in WINDOWS.items():
        assert 0 < l < h < UNIT//1000 and 0 < rad <= UNIT//100000
        a, b = terminals(k)
        assert 0 < a < b < 1
        assert theta(a) == Q(P+rad, UNIT) and theta(b) == Q(P-rad, UNIT)
        for r in (a, b):
            assert a < (3+2*r)/(8+5*r) < b


def read_word(line, incoming, outgoing, start):
    x, y = line.split()
    m = matched(x, y, start)
    a, b, c, d = m
    assert min(m) > 0 and a*d-b*c == 1
    for r in incoming:
        assert outgoing[0] <= (a*r+c)/(b*r+d) <= outgoing[1]
    return m


def direct(size, radius):
    l, h, _ = WINDOWS[11]
    gains = []
    for line in (HERE/f"{size}.txt").read_text().splitlines():
        a, b, c, d = read_word(line, box(0), terminals(11), True)
        c, d = a+2*c, b+2*d
        gains.append((((B0*c+d)/DEN1)**2, ((B1*c+d)/DEN0)**2))
    assert len(gains) == size
    for (a, b), (c, d) in zip(gains, gains[1:]):
        assert b < c and h*a >= l*d
    assert l*R1*gains[0][1] <= h*gains[-1][0]
    assert radius*UNIT*gains[0][1] <= h
    assert (h**33 < R0*l**33) and (h**34 > R1*l**34)
    return dict(pairs=size, radius=str(radius))


def multiplier(m, incoming):
    a, b, c, d = m
    lower = []
    upper = []
    for r in incoming:
        x, y = a*r+c, b*r+d
        lower.append(((B0*x+y)/(1+B1*r))**2)
        upper.append(((B1*x+y)/(1+B0*r))**2)
    return min(lower), max(upper)


def merge(arcs):
    result = []
    for a, b in sorted(arcs):
        if result and a <= result[-1][1]:
            if b > result[-1][1]:
                result[-1] = (result[-1][0], b)
        else:
            result.append((a, b))
    return result


def normalized(gain):
    low, high = gain
    j = 0
    while R1**(j+1) <= low:
        j += 1
    for k in (j, j+1, j+2):
        l = int(low*T/R1**k)
        h = -int((-high*T/R0**k)//1)
        assert l > 0
        if l <= TOP and h*TOP >= T*T:
            yield k, l, h


def pull(arcs, l, h):
    for a, b in arcs:
        if a*T > l*TOP:
            break
        if b < h:
            continue
        first = max(T, (a*T+l-1)//l)
        last = min(TOP, b*T//h)
        if first < last:
            yield first, last


def layered():
    l, h, _ = WINDOWS[14]
    # Each row at cost c works for every exponent m >= c.
    current = {0: [(T, h*T//l)]}
    source = iter((HERE/"layers.txt").read_text().splitlines())
    after = terminals(14)
    reports = []
    for width in (Q("0.000026"), Q("0.000031"), 0):
        incoming = box(width)
        tag, count = next(source).split()
        assert tag == "layer" and int(count) > 0
        result = {}
        for i in range(int(count)):
            m = read_word(next(source), incoming, after, width == 0)
            for k, lo, hi in normalized(multiplier(m, incoming)):
                for cost, arcs in current.items():
                    c = cost+k
                    if c <= 20:
                        # At the last stage only budgets 19 and 20 matter.
                        bucket = c if width else max(c, 19)
                        result.setdefault(bucket, []).extend(pull(arcs, lo, hi))
            if i % 16 == 15:
                result = {c: merge(a) for c, a in result.items() if a}
        current = {c: merge(a) for c, a in result.items() if a}
        union = merge([p for a in current.values() for p in a])
        assert union
        reports.append(dict(words=int(count), arcs=len(union),
                            by_cost={c: len(current[c]) for c in sorted(current)}))
        after = incoming
    assert next(source, None) is None and union == [(T, TOP)]
    a, b = current[19][0]
    assert a == T and 96*T <= 10*b <= 10*TOP
    radius = Q(68, 10**42)
    initial = ((B1+2)/DEN0)**2
    assert radius*initial*UNIT*R1**19 <= l*Q(96, 10)
    return dict(stages=reports, prefix="9.6", radius=str(radius))


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    initial_checks()
    return dict(direct=[direct(34, Q(58, 10**27)), direct(35, Q(17, 10**25))],
                layered=layered())


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
