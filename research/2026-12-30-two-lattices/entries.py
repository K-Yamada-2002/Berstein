"""One primitive matrix and one three-ban chart pair for each small determinant."""
import json
from math import isqrt
from pathlib import Path

P = Path(__file__).resolve().parents[1] / '2026-12-28-projective'
cfg = json.loads((P / 'ordinary.json').read_text())
rows = [list(map(int, x.partition('|')[0].split()))
        for x in (P / 'ordinary.txt').read_text().splitlines()]


def mul(X, Y):
    a, b, c, d = X
    e, f, g, h = Y
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def adj(A):
    a, b, c, d = A
    return d, -b, -c, a


def accepts(H, i, j):
    p, b, g, q = mul(mul(cfg['charts'][j], H), adj(cfg['charts'][i]))
    z = -b
    if q > p:
        q, p, i, j, z, g = p, q, j, i, -z, -g
    unit, s = cfg['unit'], p + q
    if q <= 0 or abs(g)*unit > cfg['radii'][j]*p + cfg['radii'][i]*q:
        return False
    C = cfg['cuts']
    for k in range(12):
        if C[k]*s <= unit*q <= C[k+1]*s:
            bands = rows[12*(2*(10*i+j)+1)+k]
            for left, right in zip(bands[::2], bands[1::2]):
                x, y = left-18, right-18
                if x*36*s+x*x*g <= z*36*36 <= y*36*s+y*y*g:
                    return True
    return False


def proposals(n):
    s = isqrt(4*n-1)+1
    l = (s-isqrt(s*s-4*n))//2
    for a in (l, l+1, l-1):
        yield a, s-a, 3, 3
    m = isqrt(n)
    for states in ([3], range(10)):
        for a in range(max(m//2, 1), 2*m+2):
            for d in range(max(n//a-2, 1), n//a+4):
                for i in states:
                    for j in states:
                        yield a, d, i, j


def main():
    for n in range(1, 90001):
        for a, d, i, j in proposals(n):
            if accepts((a, a*d-n, 1, d), i, j):
                print(n, a, d, i, j)
                break
        else:
            raise ValueError(n)


if __name__ == '__main__':
    main()
