"""Exact maxima of the symmetric background shifts from search/languages.txt."""
from fractions import Fraction as F
from functools import lru_cache
from heapq import heappop, heappush
import json
from math import isqrt, lcm
from pathlib import Path

from chart import Language, cf_matrix, digits
from verify import background, inward

HERE = Path(__file__).resolve().parent


def core(lg):
    live = set(lg.states)
    edges = {s: set(lg.transitions[s].values())-{None} for s in live}
    while True:
        new = {t for s in live for t in edges[s]}
        assert new <= live
        if live == new:
            break
        live = new
    assert live
    p = min(live)
    for backwards in (False, True):
        seen = {p}
        while True:
            if backwards:
                new = seen | {s for s in live if edges[s] & seen}
            else:
                new = seen | {t for s in seen for t in edges[s]}
            if new == seen:
                break
            seen = new
        assert seen == live
    return len(live)


def radical(period):
    p, u, q, v = cf_matrix(digits(period))
    r = (q-u)**2+4*p*v
    # Extract only small square factors. The radical need not be square-free.
    a, i = 1, 2
    while i <= 1000 and i*i <= r:
        if r % (i*i) == 0:
            r //= i*i
            a *= i
        else:
            i += 1
    assert r > 1 and isqrt(r)**2 != r and a*a*r == (q-u)**2+4*p*v
    return r, a, u-q, 2*v


def expression(stems, cycles):
    base, coeff = F(3), {}
    for s, w in zip(stems, cycles):
        r, a, b, c = radical(w)
        p, u, q, v = cf_matrix(digits(s))
        x, y, z, t = p*c+u*b, u*a, q*c+v*b, v*a
        base += F(x*z-r*y*t, z*z-r*t*t)
        coeff[r] = coeff.get(r, F(0)) + F(y*z-x*t, z*z-r*t*t)
    d = lcm(base.denominator, *(x.denominator for x in coeff.values()))
    terms = [int(d*base)]
    for r in sorted(coeff):
        if coeff[r]:
            terms.extend([int(d*coeff[r]),r])
    return terms + [d]


def periodic_word(stems, periods):
    """Return a full period at the marked digit, or None if none exists."""
    step = lcm(*map(len, periods))

    def symbol(i):
        if i == 0:
            return "3"
        side = int(i>0)
        k = abs(i)-1
        s, p = stems[side], periods[side]
        return s[k] if k<len(s) else p[(k-len(s))%len(p)]

    # Outside the listed indices both symbols lie in a common periodic tail.
    for i in range(-len(stems[0])-step, len(stems[1])+1):
        if symbol(i) != symbol(i+step):
            return None
    return "".join(symbol(i) for i in range(step))


def maximum(words):
    assert words and set(words) == {w[::-1] for w in words}
    assert all(w and set(w)<=set("123") for w in words)
    lg = Language([1,2,3], map(digits,words))
    size = core(lg)
    m = max(map(len,words))-1

    @lru_cache(None)
    def ends(w):
        return lg.endpoint_outer(digits(w), False, 100)

    def sequence(w):
        state = lg.scan(digits(w))
        tail = lg.extremal_tail(state, len(w)%2 == 1)
        assert tail is not None
        return w+"".join(map(str,tail.prefix)), "".join(map(str,tail.period))

    queue = [(F(-5), "", "")]
    best, cases, leaves = F(18,5), 0, []
    while queue:
        score, l, r = heappop(queue)
        if -score < best:
            break
        cases += 1
        if len(l)==len(r)==m:
            best = max(best, 3+ends(l)[0]+ends(r)[0])
            leaves.append((-score,l,r))
            continue
        for d in "123":
            a,b = (l+d,r) if len(l)<=len(r) else (l,r+d)
            if any(w in a[::-1]+"3"+b for w in words):
                continue
            x,y = ends(a),ends(b)
            if x is not None and y is not None:
                heappush(queue, (-3-x[1]-y[1],a,b))
    winners = {(l,r) for h,l,r in leaves if h>=best}
    l,r = min(winners)
    assert winners == {(l,r),(r,l)}
    high = 3+ends(l)[1]+ends(r)[1]
    assert F(18,5) < best <= high
    assert inward(best,True,24) == inward(high,True,24)
    stems, periods = map(list, zip(sequence(l),sequence(r)))
    alg = expression(stems,periods)
    result = dict(core=size, windows=cases, radius=m, stems=stems, period=periods,
                  algebraic=alg, upper=inward(high,True,24),
                  periodic=periodic_word(stems, periods))
    assert background(result) == alg
    return result


def candidates():
    lines = iter((HERE/"search/languages.txt").read_text().splitlines())
    for line in lines:
        if line == "over limit":
            continue
        bound, _, _, *bans = line.split()
        tag = next(lines).split()[0]
        yield tag, bound, sorted(set(bans) | {w[::-1] for w in bans})


def main():
    results = {}
    for tag, bound, bans in candidates():
        assert tag == "cp"+str(len(results)+1)
        item = maximum(bans)
        assert F(item["upper"]) <= F(bound)
        results[tag] = dict(bound=bound, bans=bans, **item)
    assert len(results)==35
    values = {}
    for item in results.values():
        # Distinct enclosing bins here are disjoint as half-open intervals.
        key, alg = item["upper"], item["algebraic"]
        assert values.setdefault(key, alg) == alg
    assert len(values) == 31
    print(json.dumps(results,indent=2))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
