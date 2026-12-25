"""Uniform one-sided exits from BOTH extremes of the 4.1 fibre."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
FIBER = HERE.parents[1] / '2026-12-20-fiber'
sys.path.insert(0, str(FIBER))
from projection import classification, determinize

J = F(5, 19), F(19, 24)
CAP = F("4.098")


@lru_cache(None)
def span(w):
    l, h = J
    for k in reversed(w):
        l, h = 1/(int(k)+h), 1/(int(k)+l)
    return l, h


def extreme(g, start, up):
    i, word = start, ''
    for k in range(21):
        f = min if up ^ (k % 2) else max
        d = f(j for j, t in enumerate(g[i], 1) if t >= 0)
        i = g[i][d-1]
        word += str(d)
    return word


def alternative(graph, start, up):
    word = extreme(graph, start, up)
    for k in range(14, 21):
        for v in ('1', '2', '3', '33'):
            digit = v[0]
            if not (digit < word[k] if up ^ (k % 2) else digit > word[k]):
                continue
            # All changed windows of radius seven, including preceding centres.
            s = word[:k] + v + '2'*14
            values = [
                3 + span(s[i-7:i][::-1])[1] + span(s[i+1:i+8])[1]
                for i in range(k-7, k+len(v)) if s[i] == '3']
            cap = max([F(4)] + values)
            if cap < CAP:
                return k, v, cap, word
    raise ValueError((start, up))


def mat(w):
    a, b, c, d = 1, 0, 0, 1
    for k in map(int, w):
        a, b, c, d = b, a+b*k, d, c+d*k
    return a, b, c, d


def mul(M, N):
    a, b, c, d = M
    e, f, g, h = N
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def main():
    old = subprocess.check_output([sys.executable, '-BS', str(FIBER/'check.py')])
    assert (FIBER/'check.json').read_bytes() == old
    graph, _ = classification()
    edges, _ = determinize(graph)
    assert len(edges) == 179
    sep = min(span(str(i))[0]-span(str(i+1))[1] for i in (1, 2))
    assert sep > F(1, 100)
    exits = [alternative(edges, i, side)
             for i in range(len(edges)) for side in (False, True)]
    text = ''.join(f'{k} {v} {cap} {word}\n' for k, v, cap, word in exits)
    A, B = mat('12221'), mat('22112')
    T = (-7, 9, 8, 4)
    D = (-10, 11, 0, 10)
    assert mul(D, mat('12')) == mul(mat('21'), T)
    assert mul(T, A) == mul(B, T)
    # T maps the attracting fixed point of A to a positive point.
    assert T[0]+T[1] > 0 and T[2] > 0 and T[3] > 0
    assert all(('12'+'12221'*n+'21') == ('12'+'12221'*n+'21')[::-1]
               for n in range(3))
    return dict(fiber_sha256=sha256(old).hexdigest(), states=len(edges),
                tests=len(exits), first_gap=str(sep),
                lengths=dict(sorted(Counter(k for k, *_ in exits).items())),
                choices=dict(sorted(Counter(v for _, v, *_ in exits).items())),
                height_cap=str(max(h for _, _, h, _ in exits)),
                exits_sha256=sha256(text.encode()).hexdigest(), A=A, B=B, T=T)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(main(), indent=2))
