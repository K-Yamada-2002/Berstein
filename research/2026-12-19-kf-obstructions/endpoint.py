"""Exact one-parameter endpoint-return charts for the 131 language.

The prefixes are A U^n and B V^n, where U,V are legal four-digit
lower-extremum periods.  Their matrices are K_n(M-t_n I), t_n=K_{n-1}/K_n.
The common K_n cancels, so overlap tests retain the correlation between both
denominator ratios and derivative scales.  Comparisons clear their positive
denominators and use Q(sqrt(10)) Bernstein coefficients.

This is a diagnostic, not a sum-set certificate: finite descendant hulls are
outer covers.  A certified gap excludes actual sums; a hull cover alone does
not prove that its interval consists of actual sums.
"""
from __future__ import annotations

from math import comb
from fractions import Fraction as Q
from functools import lru_cache

from language import Language
from quadratic import Quad, cf, matrix, tail_endpoint

LANGUAGE = Language((1, 2, 3), ((1, 3, 1),))


def polynomial_mul(a, b):
    out = [Quad(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def bernstein_nonnegative(poly, bounds, depth=3):
    """Sufficient, exact positivity test; unresolved boxes are rejected."""
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    if all(x == 0 for x in poly):
        return True
    low, high = bounds
    n = len(poly) - 1
    power = [sum((poly[i] * comb(i, j) * low ** (i - j)
                  for i in range(j, n + 1)), Quad(0)) * (high - low) ** j
             for j in range(n + 1)]
    coefficients = [sum((power[j] * Q(comb(k, j), comb(n, j))
                         for j in range(k + 1)), Quad(0)) for k in range(n + 1)]
    if all(x >= 0 for x in coefficients):
        return True
    if not depth or any(x < 0 for x in (coefficients[0], coefficients[-1])):
        return False
    middle = (low + high) / 2
    return (bernstein_nonnegative(poly.copy(), (low, middle), depth - 1)
            and bernstein_nonnegative(poly.copy(), (middle, high), depth - 1))


def padd(first, second):
    out = [Quad(0)] * max(len(first), len(second))
    for poly in (first, second):
        for i, value in enumerate(poly):
            out[i] += value
    return out


def peval(poly, value):
    result = Quad(0)
    for coefficient in reversed(poly):
        result = result * value + coefficient
    return result


def legal_words(state, length):
    result = [()]
    for _ in range(length):
        result = [word + (digit,) for word in result
                  for digit in LANGUAGE.allowed_digits(LANGUAGE.scan(state + word))]
    return tuple(result)


class Chart:
    def __init__(self, left, right, start=2, subdivision=3):
        assert start >= 1
        self.seeds = (tuple(left), tuple(right))
        self.subdivision = subdivision
        self.checks = 0
        self.sides = []
        for seed in self.seeds:
            state = LANGUAGE.scan(seed)
            assert state is not None
            parity = len(seed) % 2
            anchor = tail_endpoint(LANGUAGE, state, not parity)
            period = LANGUAGE.extremal_tail(state, not parity).digits(4)
            a, b, c, d = matrix(period)
            assert a*d-b*c == 1 and a+d == 38
            assert cf(period, anchor) == anchor
            stable_state = LANGUAGE.scan(seed + period)
            assert tail_endpoint(LANGUAGE, stable_state, not parity) == anchor
            assert LANGUAGE.scan(stable_state + period) == stable_state
            _, _, sc, sd = matrix(seed)
            C = [Quad(sc*a+sd*c), Quad(-sc)]
            D = [Quad(sc*b+sd*d), Quad(-sd)]
            assert 0 < anchor < 1
            self.sides.append({"seed": seed, "state": stable_state,
                               "parity": parity, "anchor": anchor,
                               "period": period, "C": C, "D": D})
        previous, current = 0, 1
        for _ in range(1, start):
            previous, current = current, 38*current-previous
        self.box = Q(previous, current), Quad(19, -6).enclosure(70)[1]
        lo, hi = self.box
        assert lo < hi and lo <= 1/(38-lo) and 1/(38-hi) <= hi
        for side in self.sides:
            # These linear functions are positive throughout the parameter box.
            assert all(peval(side["C"], t) > 0 and peval(side["D"], t) > 0
                       for t in self.box)
        self.start = start
        self.lower = sum((cf(side["seed"], side["anchor"])
                          for side in self.sides), Quad(0))
        for i, side in enumerate(self.sides):
            lower, upper = self.endpoints(i, ())
            assert lower == side["anchor"]
            assert (-1 if side["parity"] else 1)*(upper-lower) > 0
            prefix = side["seed"] + side["period"]*start
            assert LANGUAGE.scan(prefix) == side["state"]
            assert cf(prefix, side["anchor"]) == cf(side["seed"], side["anchor"])

    @lru_cache(None)
    def endpoints(self, side_id, word):
        side = self.sides[side_id]
        state = LANGUAGE.scan(side["state"] + word)
        assert state is not None
        minimum = (side["parity"] + len(word)) % 2 == 0
        return tuple(cf(word, tail_endpoint(LANGUAGE, state, minimize))
                     for minimize in (minimum, not minimum))

    @lru_cache(None)
    def endpoint(self, left, right, theta):
        return tuple(tuple((x, coefficient) for x, coefficient in
                           zip(self.endpoints(i, word), (1-theta, theta))
                           if coefficient)
                     for i, word in enumerate((left, right)))

    @lru_cache(None)
    def pole(self, side_id, x):
        side = self.sides[side_id]
        return tuple(padd(side["D"], [c*x for c in side["C"]]))

    @lru_cache(None)
    def side_rational(self, side_id, terms):
        side = self.sides[side_id]
        coefficients = {}
        for x, weight in terms:
            if x != side["anchor"]:
                coefficients[x] = coefficients.get(x, Q(0)) + weight
        coefficients = {x: weight for x, weight in coefficients.items() if weight}
        if not coefficients:
            return (Quad(0),), (Quad(1),)
        xs = sorted(coefficients)
        denominator = list(self.pole(side_id, side["anchor"]))
        for x in xs:
            pole = self.pole(side_id, x)
            assert all(peval(pole, t) > 0 for t in self.box)
            denominator = polynomial_mul(denominator, pole)
        assert all(peval(self.pole(side_id, side["anchor"]), t) > 0
                   for t in self.box)
        numerator = [Quad(0)]
        sign = -1 if side["parity"] else 1
        for x in xs:
            summand = [sign*coefficients[x]*(x-side["anchor"])]
            for y in xs:
                if x != y:
                    summand = polynomial_mul(summand, self.pole(side_id, y))
            numerator = padd(numerator, summand)
        return tuple(numerator), tuple(denominator)

    @lru_cache(None)
    def difference(self, first, second):
        fractions = []
        for i in (0, 1):
            terms = first[i] + tuple((x, -weight) for x, weight in second[i])
            fractions.append(self.side_rational(i, terms))
        (na, da), (nb, db) = fractions
        return tuple(padd(polynomial_mul(na, db), polynomial_mul(nb, da)))

    @lru_cache(maxsize=200000)
    def ge(self, first, second):
        self.checks += 1
        return bernstein_nonnegative(list(self.difference(first, second)),
                                     self.box, self.subdivision)

    def family(self, depth):
        words = [legal_words(side["state"], depth) for side in self.sides]
        return [(u, v, self.endpoint(u, v, Q(0)), self.endpoint(u, v, Q(1)))
                for u in words[0] for v in words[1]]


def replay(cert):
    """A fixed gap of the original R_2, at every period n >= 2."""
    assert cert["seeds"] == "13|22" and cert["periods"] == [[3, 1, 3, 2]] * 2
    assert (cert["start"], cert["depth"], cert["subdivision"]) == (2, 3, 3)
    chart = Chart((1, 3), (2, 2), 2, 3)
    assert list(map(str, chart.box)) == cert["parameter_box"]
    assert chart.lower.data() == cert["lower_endpoint"] == ["249/481", "100/481"]
    period = (3, 1, 3, 2)
    assert all(s["period"] == period for s in chart.sides)
    gap = cert["gap"]
    a, b = Q(gap["relative_lower"]), Q(gap["relative_upper"])
    assert 0 < a < b < 1
    bottom, top = (chart.endpoint((), (), x) for x in (a, b))
    family = chart.family(3)
    labels = gap["descendant_separation"]
    assert len(labels) == len(family) == 676
    for label, (_, _, lo, hi) in zip(labels, family):
        assert label in ("left", "right")
        assert chart.ge(bottom, hi) if label == "left" else chart.ge(lo, top)
    next_top = chart.endpoint(period, period, b)
    assert chart.ge(top, next_top)
    escapes = 0
    for i, side in enumerate(chart.sides):
        for w in legal_words(side["state"], 4):
            if w != period:
                pair = (w, ()) if i == 0 else ((), w)
                assert chart.ge(chart.endpoint(*pair, Q(0)), next_top)
                escapes += 1
    assert escapes == 148 == gap["escape_branches"]
    assert all(gap[k] is True for k in ("period_return_nested", "accumulating_endpoint_gaps",
                                      "all_escape_branches_above_next_gap_upper"))
    return dict(lower=chart.lower.data(), a=str(a), b=str(b), descendants=len(labels),
                escapes=escapes, relative_width=str(b/a - 1))
