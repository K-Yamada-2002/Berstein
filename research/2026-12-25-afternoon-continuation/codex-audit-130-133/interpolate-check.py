"""Verify the interpolating words, the no-split pressure bounds and the exponents."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json

J = F(263, 1000), F(792, 1000)
RADIUS = 24
N = 10**10
LOW = '131 2313 3132 21323 32312'.split()
HIGH = '1313 3131'.split()


def span(w):
    lo, hi = J
    for c in reversed(w):
        lo, hi = 1/(int(c)+hi), 1/(int(c)+lo)
    return lo, hi


def upper(w):
    # Empty left and right parts allow arbitrary ternary past and future.
    k = RADIUS
    return max([2+2*J[1]] + [3+span(w[max(i-k, 0):i][::-1])[1]+span(w[i+1:i+1+k])[1]
                              for i, c in enumerate(w) if c == '3'])


def safe(word, period, tail, bound):
    v = word + period*60 + tail
    assert len(period) <= 6 and len(period)*60 >= 2*RADIUS+2*len(period)
    h = upper(v)
    assert h < bound
    return str(h)


def extremal(first, maximize, prefix, period, bans):
    # Greedy extremum until a repeat of the suffix, parity and desired phase.
    v = first
    m = max(map(len, bans))
    seen = set()
    assert (prefix+period)[0] == first
    while True:
        k = len(v)
        if k >= len(prefix):
            key = (k % 2, v[-m:], (k-len(prefix)) % len(period))
            if key in seen:
                return k
            seen.add(key)
        order = '123' if maximize ^ bool(k % 2) else '321'
        d = next(x for x in order if all(not (v+x).endswith(u) for u in bans))
        assert d == (prefix[k] if k < len(prefix) else period[(k-len(prefix)) % len(period)])
        v += d
        assert len(v) < 200


def words():
    low, high = F('4.082'), F('4.217')
    for c in '123':
        p, q = span(c)
        assert J[0] <= p < q <= J[1]
    for bans, cap in [(LOW, F('4.116')), (HIGH, F('4.32'))]:
        for w in bans:
            heights = [3+span(w[:i][::-1])[0]+span(w[i+1:])[0]
                       for i, c in enumerate(w) if c == '3']
            assert max(heights) > cap
    # Periodic bridges start at the marked block, end at the background.
    whole = {}
    for name, first, top, start, period, phase, bans, bound in [
        ('low1', '1', False, '', '113231', '1132', LOW, low),
        ('low3', '3', True, '', '3313', '3', LOW, low),
        ('high2', '2', True, '', '2313', '2', HIGH, high),
        ('high3', '3', True, '3313', '2313', '2', HIGH, high),
    ]:
        assert period.startswith(phase)
        v = start+period*60+phase
        back = v[::-1]
        if name == 'low3':
            assert back == v
        else:
            assert back.startswith('2')
        whole[name] = dict(repeat_at=extremal(first, top, start, period, bans),
                           bridge=safe(start, period, phase, bound))
    basic = {}
    for w in ['1133', '23111', '2133', '331', '']:
        basic[w+'222...'] = safe(w, '2', '', low)

    for first, probe, larger, forced in [
        ('1', '1133', False, '113'), ('2', '23111', True, '231'),
        ('2', '2133', False, '213'), ('3', '331', True, '331')
    ]:
        for d, e in product('123', repeat=2):
            w = first+d+e
            if w == forced:
                continue
            if larger:
                assert span(w)[1] < span(probe+'2222')[0]
            else:
                assert span(w)[0] > span(probe+'2222')[1]
    return dict(radius=RADIUS, finite=basic, periodic=whole)


@lru_cache(None)
def ceiling(a, b, p, q):
    """Smallest integer at least N*(b/a)**(p/q), with a >= b."""
    assert a >= b > 0
    t, d = N**q*b**p, a**p
    l, h = 0, N
    while l+1 < h:
        k = (l+h)//2
        if k**q*d >= t:
            h = k
        else:
            l = k
    return h


def binary(m=128, n=40):
    # Lower for no 13 or 31, upper for two choices (take digits 1 and 2).
    lower = [[N]*m for _ in range(3)]
    upper = [N]*m
    for _ in range(n):
        lo, hi = [[], [], []], []
        for i in range(m):
            ll = []
            up = []
            for j in range(1, 4):
                a = j*m+i
                b, c = m*m//(a+1), min(m-1, m*m//a)
                low = ceiling(a+1, m, 11, 10)-1
                ll.append(low*min(lower[j-1][b:c+1])//N)
                if j <= 2:
                    high = ceiling(a, m, 11, 10)
                    up.append((high*max(upper[b:c+1])+N-1)//N)
            hi.append(sum(up))
            for k in range(3):
                lo[k].append(sum(v for j, v in enumerate(ll) if abs(k-j) < 2))
        lower, upper = lo, hi
    l, h = min(map(min, lower)), max(upper)
    assert l > N and h < N
    return dict(mesh=m, length=n, scale=N, lower=l, upper=h)


def ratio(w):
    c, d = 1, 4
    for j in map(int, w):
        c, d = d, j*d+c
    return d


def run():
    s = F(4, 25)
    B = [[ratio(w) for w in pair] for pair in [('113', '231'), ('213', '331')]]
    assert B == [[32, 40], [48, 56]]
    assert all(sum(ceiling(d, 4, 8, 25) for d in pair) < N for pair in B)
    rates = {}
    for name, D, z, bound in [('all', F(199, 282), s, F('6.54')),
                               ('low', F(33, 50), F(0), 4),
                               ('high', F(199, 282), F(0), F('4.52'))]:
        power = D/(1-D-z)
        e = D*(4+power)
        assert D > F(1, 2) and D+z < 1 and e < bound
        rates[name] = dict(dimension=str(D+z), exponent=str(power), growth=str(e))
    return dict(words=words(), continuants=B, binary=binary(), rates=rates)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    print(json.dumps(run(), indent=2))

