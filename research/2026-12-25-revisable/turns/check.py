"""Upper bounds for trees using turns and for unrestricted digits 1, 2, 3.

All powers are bounded by integer cross-multiplication. No external data.
"""
from fractions import Fraction
import json

D = 10**11
L, R = 'L', 'R'


def flip(s):
    return s[::-1].translate(str.maketrans('LR', 'RL'))


def grammar(bans):
    # A type records the proper suffixes that occur as initial turns of rays.
    assert set(map(flip, bans)) == bans
    suffixes = sorted({e[i:] for e in bans for i in range(1, len(e)+1)})

    def prefix(letter, state):
        if any(e[0] == letter and e[1:] in state for e in bans):
            return None
        return tuple(s for s in suffixes
                     if not s or (s[0] == letter and s[1:] in state))

    cuts = [(flip(e[:k]), e[k+1:])
            for e in bans for k in range(len(e)) if e[k] == L]
    assert all(x in suffixes and y in suffixes for x, y in cuts)

    def rules(states):
        result = {}
        a, b = [{s: t for s in states if (t := prefix(letter, s))}
                for letter in (L, R)]
        for s, t in a.items():
            result.setdefault(t, []).append((s, None))
        for s, t in b.items():
            result.setdefault(t, []).append((None, s))
        for s, u in a.items():
            for t, v in b.items():
                if not any(x in s and y in t for x, y in cuts):
                    z = tuple(sorted(set(u) | set(v)))
                    result.setdefault(z, []).append((s, t))
        return result

    states = [('',)]
    sizes = [1]
    # Finite trees truncated at a common depth. Equal consecutive type sets
    # imply stability of all subsequent type sets, not equality of the trees.
    for _ in range(16):
        out = rules(states)
        sizes.append(len(out))
        if states == sorted(out):
            break
        states = sorted(out)
    else:
        raise AssertionError('no stabilization')
    number = {s: j for j, s in enumerate(states)}
    number[None] = len(states)  # distinguished zero contribution
    table = [[(number[s], number[t]) for s, t in out[a]] for a in states]
    return sizes, table


def up(a, b, p, q):
    """Ceiling of D*(a/b)**(-p/q)."""
    assert a >= b > 0 and p > 0 and q > 0
    u, v = a**p, D**q*b**p
    low, high = 0, D
    while high-low > 1:
        mid = (high+low)//2
        if mid**q*u >= v:
            high = mid
        else:
            low = mid
    assert (high-1)**q*u < v <= high**q*u
    return high


def step(a, b, c, mesh, power):
    # New argument b/a. Multiplier (a/c)^(-power).
    i, r = divmod(mesh*b, a)
    assert 0 <= i <= mesh and (i < mesh or not r)
    f = up(a, c, power.numerator, power.denominator)
    return i, min(i+1, mesh), (a-r)*f, r*f, a*D


def certificate(w, fn, n):
    # Produce any trial vector. Only the last check is needed for soundness.
    for _ in range(n):
        w = fn(w)
    z = fn(w)
    assert all(len(a) == len(b) for a, b in zip(w, z, strict=True))
    pairs = [(x, y) for a, b in zip(w, z) for x, y in zip(a, b)]
    assert all(0 < y < x for x, y in pairs)
    return {'rounds': n, 'minimum': min(x for x, _ in pairs),
            'maximum': max(x for x, _ in pairs),
            'growth_ppb_upper': max((10**9*y+x-1)//x for x, y in pairs)}


def turn_case(bans, mesh, dimension, n):
    sizes, table = grammar(bans)
    m = mesh
    left = [step(m+i, i, m, m, 2*dimension) for i in range(m+1)]

    def apply(w):
        def line(data, sign):
            i, j, a, b, c = data
            if sign:
                i, j = m-i, m-j
            return [(x*a+y*b+c-1)//c for x, y in zip(w[i], w[j])] + [0]

        out = []
        for k in range(m+1):
            l, r = line(left[k], False), line(left[m-k], True)
            out.append([max(l[i]+r[j] for i, j in t) for t in table])
        return out

    proof = certificate([[D]*len(table) for _ in range(m+1)], apply, n)
    return dict(bans=sorted(bans), mesh=m, upper=str(dimension), sizes=sizes,
                rules=sum(map(len, table)), **proof)


def digit_case(mesh, dimension, n):
    m = mesh
    params = [[step(d*m+i, m, m, m, 2*dimension) for d in (1, 2, 3)]
              for i in range(m+1)]

    def apply(w):
        w, = w
        return [[sum((w[i]*a+w[j]*b+c-1)//c for i, j, a, b, c in line)
                 for line in params]]

    proof = certificate([[D]*(m+1)], apply, n)
    return dict(mesh=m, upper=str(dimension), **proof)


def verify():
    simple = {'LLLL', 'RRRR'}
    avoid = simple | {'LRLLLRL', 'RLRRRLR'}
    d, e = Fraction(118, 401), Fraction(199, 282)
    assert d+e < 1
    return dict(ternary_tree=turn_case(simple, 64, Fraction(21, 50), 160),
                no_131_tree=turn_case(avoid, 32, d, 180),
                free_ternary=digit_case(128, e, 30),
                total=str(d+e), deficit=str(1-d-e))


if __name__ == '__main__':
    print(json.dumps(verify(), indent=2))
