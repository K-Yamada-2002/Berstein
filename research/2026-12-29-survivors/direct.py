"""Cross-check the first four samples by enumerating all reduced centers."""
from fractions import Fraction as F
from math import gcd, isqrt
import json
from pathlib import Path


def check(record):
    q, N = F(record["q"]), record["N"]
    s = 10**56 * N**4
    width = s//(N*N)
    for name in ("left", "at", "right"):
        data = record[name]
        t = q + F(data["v"])/N**4
        p = int(t*s)
        assert F(p, s) == t
        d = p-3*s
        events = []
        for n in range(1, N+1):
            u = p*p*n*n
            a = (isqrt(u+4*s*s)+n)//(2*n)
            b = (isqrt(u-4*s*s)+n)//(2*n)
            for j in range(n+1):
                if gcd(j, n) == 1:
                    c = p//2+(j*s+n//2)//n
                    events.append((c-a, c-b, (j, n)))
        events.sort()
        pieces = []
        last = lab = None
        for a, b, c in events:
            if last is not None:
                assert min(abs(a-last), abs(b-last)) > 12
                if a > last:
                    pieces.append((last, a, lab, c))
            if last is None or b > last:
                last, lab = b, c
        total = count = slope = zeros = 0
        for a, b, i, j in pieces:
            for u, v, k, l in pieces:
                if a+u > d+width+12 or b+v < d-width-12:
                    continue
                lo, hi = max(a, d-v), min(b, d-u)
                if lo < hi:
                    count += 1
                    total += hi-lo
                for x, y, jump in ((a+u, (i, k), 1), (b+v, (j, l), 1),
                                   (a+v, (i, l), -1), (b+u, (j, k), -1)):
                    assert abs(x-d) > 12
                    if x < d:
                        slope += jump
                    (c, m), (e, n) = y
                    if jump < 0 and n == m and (c+e)*s == n*d:
                        assert abs(abs(x-d)-width) > 12
                        if abs(x-d) < width:
                            zeros += 1
        assert count == data['boxes']
        assert (total-6*count)*data['grid'] <= s*data['upper']
        assert (total+6*count)*data['grid'] >= s*data['lower']
        if name == "at":
            assert slope == data["slope"] and zeros == data["pairs"]
    print(q, N, "ok")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    for record in json.loads(Path(__file__).with_name("sample.json").read_bytes()):
        if record["N"] <= 300:
            check(record)
