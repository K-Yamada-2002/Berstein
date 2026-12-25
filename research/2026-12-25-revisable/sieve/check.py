"""A finite graph test for gaps. Uses integers and fractions only."""

from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import gcd, isqrt
import json
import sys


def graph(bans):
    """Read the longest suffix that is a proper prefix of a ban."""
    states = {''}
    for w in bans:
        states.update(w[:k] for k in range(1, len(w)))
    v = sorted(states)
    idx = {s: i for i, s in enumerate(v)}
    out = [[] for _ in v]
    rev = [[] for _ in v]
    for i, w in enumerate(v):
        for d in '123':
            u = w+d
            if any(u[k:] in bans for k in range(len(u))):
                continue
            j = next(idx[u[k:]] for k in range(len(u)+1) if u[k:] in idx)
            out[i].append((d, j))
            rev[j].append((d, i))
    root = 0
    for _ in range(max(map(len, v))+1):
        root = next(j for d, j in out[root] if d == '2')
    assert ('2', root) in out[root]

    def reach(edges):
        seen = {root}
        todo = [root]
        for i in todo:
            for _, j in edges[i]:
                if j not in seen:
                    seen.add(j)
                    todo.append(j)
        return seen

    component = reach(out) & reach(rev)
    rest = set(range(len(v))) - component
    while True:
        nxt = {i for i in rest if any(j in rest for d, j in out[i])}
        if nxt == rest:
            break
        rest = nxt
    order = sorted(component)
    ren = {u: k for k, u in enumerate(order)}

    def clean(edges):
        return [[(d, ren[j]) for d, j in edges[i] if j in component] for i in order]
    return clean(out), clean(rev), len(v), not rest


def policy(edges):
    """Lexicographically minimize digit, 4-digit, digit, 4-digit, ..."""
    n = len(edges)
    ranks = [0]*(2*n)
    classes = 1
    choices = [[(int(d) if s == 0 else 4-int(d), 2*j+1-s) for d, j in row]
               for row in edges for s in (0, 1)]
    for t in range(2*n+1):
        winners = [min((d, ranks[j], j) for d, j in row) for row in choices]
        keys = sorted(set(f[:2] for f in winners))
        ranking = {f: i for i, f in enumerate(keys)}
        ranks = [ranking[f[:2]] for f in winners]
        if len(keys) == classes:
            return [(str(d if i % 2 == 0 else 4-d), j)
                    for i, (d, r, j) in enumerate(winners)]
        assert len(keys) > classes
        classes = len(keys)
    raise AssertionError("nonstabilization")


def orbit(pol, i):
    w, seen = '', {}
    i *= 2
    while i not in seen:
        seen[i] = len(w)
        d, i = pol[i]
        w += d
    return w[:seen[i]], w[seen[i]:]


def prefix(o, n):
    u, v = o
    return (u+v*((n+len(v)-1)//len(v)))[:n]


def same(u, v):
    a, b = len(u[1]), len(v[1])
    n = max(len(u[0]), len(v[0])) + a*b//gcd(a, b)
    return prefix(u, n) == prefix(v, n)


@lru_cache(100000)
def mat(w):
    a, b, c, d = 1, 0, 0, 1
    for x in w:
        e = int(x)
        a, b, c, d = b, a+b*e, d, c+d*e
    return a, b, c, d


def low(w):
    a, b, c, d = mat(w)
    x, y = (1, 4) if len(w) % 2 == 0 else (4, 5)
    return F(a*x+b*y, c*x+d*y)


def bounds(o, bits):
    """Enclose a periodic CF by first enclosing the positive fixed point."""
    a, b, c, d = mat(o[1])
    disc = (d-a)**2+4*b*c
    n = ((a-d) << bits) + isqrt(disc << (2*bits))
    z = 2*c << bits
    e, f, g, h = mat(o[0])
    assert n > 0
    return sorted(F(e*x+f*z, g*x+h*z) for x in (n, n+1))


def strike(left, right, t, bits):
    """Balance the two denominators. Record one forced central violation."""
    p, q = prefix(left, 2*bits), prefix(right, 2*bits)
    i = j = 0
    for _ in range(2*bits):
        x, y = p[:i], q[:j]
        if 3+low(x)+low(y) > t:
            while i and 3+low(p[:i-1])+low(y) > t:
                i -= 1
            while j and 3+low(p[:i])+low(q[:j-1]) > t:
                j -= 1
            return p[:i][::-1]+'3'+q[:j], 3+low(p[:i])+low(q[:j])
        if mat(x)[3] <= mat(y)[3]:
            i += 1
        else:
            j += 1
    raise ArithmeticError("increase bits")


def step(bans, t, bits):
    out, rev, raw, whole = graph(bans)
    right, left = policy(out), policy(rev)
    new = {}
    peaks = []
    for i, edges in enumerate(out):
        for d, j in edges:
            if d != '3':
                continue
            x, y = orbit(left, i), orbit(right, j)
            l, h = bounds(x, bits)
            p, q = bounds(y, bits)
            peaks.append((3+l+p, 3+h+q, x, y))
            if 3+l+p > t:
                word, z = strike(x, y, t, bits)
                for w in [word, word[::-1]]:
                    assert w not in bans and z > t
                    new[w] = max(new.get(w, 0), z)
            elif 3+h+q >= t:
                raise ArithmeticError("unresolved comparison with t")
    assert peaks
    top = max(l for l, h, x, y in peaks)
    end = max(h for l, h, x, y in peaks)
    assert top > 4
    options = [(x, y) for l, h, x, y in peaks if h >= top]
    return new, top, end, options, dict(states=len(out), raw=raw, all_cycles=whole)


def rounded(x, up):
    q = 10**24
    n = -(-x*q//1) if up else x*q//1
    return str(n//q)+'.'+str(n % q).zfill(24)


def run(point, cap=35, bits=116, reference=None):
    t = F(point)
    assert 4 < t < F(22, 5)
    bans = set()
    upper = F(22, 5)
    for k in range(cap+1):
        new, lo, hi, options, stats = step(bans, t, bits)
        if not new or k == cap:
            break
        bans.update(new)
        upper = min(upper, min(new.values()))
    if reference is not None:
        assert not new and stats["all_cycles"] and lo < hi < t < upper
        for x, y in options:
            assert any(same(x, a) and same(y, b)
                       for a, b in (reference, reference[::-1]))
    key = sha256('\n'.join(sorted(bans)).encode("ascii")).hexdigest()
    result = dict(point=point, rounds=k, bans=len(bans), sha256=key,
                  longest=max(map(len, bans), default=0), **stats,
                  peak=[rounded(lo, False), rounded(hi, True)])
    if not new:
        result.update(status="gap_M" if stats["all_cycles"] else "gap_C",
                      next_bound=rounded(upper, False), candidates=options)
    else:
        result.update(status="unknown", further_bans=len(new))
    return result


# Only the equality comparison uses these independent left endpoint data.
# See 2026-12-09-gap-40806-five and 2026-11-30-gap-4080500.
tests = {
    "4.080492": (("12113", "323111"), ("2132132112", "3313")),
    "4.08050004": (("1211331132", "231113"), ("21321331", "3313")),
    "4.0805011": (("12113311", "3313"), ("2132133", "113231")),
    "4.08053805": (("1233111121", "3313"), ("2111133111", "3313")),
    "4.0806231": (("1233121212", "1333"), ("211113321321", "111323")),
    "4.0806232": (("12331212", "1333"), ("211113321321", "111323")),
}


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("assertions required")
    if len(sys.argv) == 1:
        results = [run(t, reference=reference) for t, reference in tests.items()]
        results += [run("4.1", 20), run("4.10000001", 15), run("4.236", 13)]
    else:
        results = [run(t, int(sys.argv[1])) for t in sys.argv[2:]]
    print(json.dumps(results, indent=2))
