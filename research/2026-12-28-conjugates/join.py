"""Check exact bridges from the periodic phases used by examples.py to 2."""
from fractions import Fraction as F
import json
from examples import LEFT

N = 17


def cf(w, x):
    for digit in map(int, w[::-1]):
        x = 1/(digit+x)
    return x


def cap(seq, i):
    assert N <= i <= len(seq)-1-N
    return int(seq[i]) + cf(seq[i-N:i][::-1], F(0)) + cf(seq[i+1:i+N+1], F(0))


def verify(period, bound, recurrent_max=False):
    p = len(period)
    ex = period*(4*N)
    ok = []
    for i in range(p):
        if cap(ex, 2*N*p+i) >= bound:
            ok.append(i)
    if recurrent_max:
        assert p == 8 and ok and len(set(i % 2 for i in ok)) == 1
    else:
        assert not ok
    # Try an immediate exit, possibly after one extra digit of the period.
    for phase in (0, 1):
        head = period*(N+1)+period[:phase]
        n = len(head)
        seq = head+"2"*(3*N)
        if any(cap(seq, i) >= bound for i in range(n-N, n+N)):
            continue
        if ok:
            # At every earlier maximizing phase ensure the right
            # tail was decreased. Use the first actual mismatch.
            k = next(j for j in range(p) if "2" != period[(phase+j) % p])
            if any((-1)**(n+k-i)*(2-int(period[(phase+k) % p])) >= 0
                   for i in ok):
                continue
        return dict(phase=phase, comparisons=ok)
    raise AssertionError(period)


def main():
    assert N % 2 == 1
    ans = {}
    for key, (t, a, b, c, d) in LEFT.items():
        ans[key] = [verify(w, F(t)-F(1,10**18), key=="rank1") for w in (b,d)]
    return ans


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(main(), indent=2))
