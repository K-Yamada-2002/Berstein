"""Independent stdlib replay of the local-return pressure certificate.

Does not import its generator, Language, or any CF arithmetic helper.  It
rebuilds the menus, matrices, exact interval images, and integer-power bounds.
"""
from __future__ import annotations

from fractions import Fraction as Q
from itertools import product

I = Q(1, 4), Q(4, 5)
B = Q(103, 250), Q(52, 125)


def legal(word):
    return all(x in (1, 2, 3) for x in word) and not any(
        word[i:i + 3] == (1, 3, 1) for i in range(len(word) - 2))


def state_empty(word):
    return legal(word) and word[-1:] != (1,) and word[-2:] != (1, 3)


def evaluate(word, x):
    for digit in reversed(word):
        x = 1 / (digit + x)
    return x


def image(interval, word):
    a, b = (evaluate(word, x) for x in interval)
    return min(a, b), max(a, b)


def contains(outer, inner):
    return outer[0] <= inner[0] <= inner[1] <= outer[1]


def continuants(word):
    p_previous, p = 1, 0
    q_previous, q = 0, 1
    for digit in word:
        p_previous, p = p, digit * p + p_previous
        q_previous, q = q, digit * q + q_previous
    return p, p_previous, q, q_previous


def check(report):
    assert report["lemma_certified"] and not report["proof_complete"]
    assert not report["interior_proved"] and not report["fixed_point_search_performed"]
    assert [(m["max_free_digits"], m["feeder_policy"]) for m in report["menus"]] == [
        (3, "three_twos"), (3, "minimal_feeder"),
        (4, "three_twos"), (4, "minimal_feeder")]
    assert report["power_outer_denominator"] == 10**12
    codes = {}
    checked_words = checked_powers = 0
    for menu in report["menus"]:
        maximum = menu["max_free_digits"]
        fixed = menu["feeder_policy"] == "three_twos"
        expected = {(2,)}
        feeders = []
        for length in range(1, maximum + 1):
            for free in product((1, 2, 3), repeat=length):
                if not legal(free):
                    continue
                for n in ((3,) if fixed else range(4)):
                    word = free + (2,) * n
                    mapped = image(B, word[::-1])
                    if state_empty(word) and contains(B, mapped):
                        expected.add(word)
                        feeders.append({"free": "".join(map(str, free)), "twos": n,
                                        "word": "".join(map(str, word)),
                                        "whole_history_image": list(map(str, mapped))})
                        break
                else:
                    raise AssertionError("missing uniform return")
        saved = {tuple(map(int, w)) for w in menu["original_words"]}
        assert expected == saved and len(saved) == menu["original_word_count"]
        assert feeders == menu["feeders"]
        code = {w for w in saved if not any(
            len(v) < len(w) and w[:len(v)] == v for v in saved)}
        assert len(code) == menu["prefix_code_word_count"] == {3: 18, 4: 50}[maximum]
        assert codes.setdefault(maximum, code) == code
        assert all(not (len(v) < len(w) and w[:len(v)] == v) for v in code for w in code)
        decompositions = {record["word"]: record["code_factors"] for record in menu["decompositions"]}
        assert set(decompositions) == set(menu["original_words"])
        for word, factors in decompositions.items():
            assert "".join(factors) == word
            assert all(tuple(map(int, f)) in code for f in factors)
            checked_words += 1
        assert len(menu["pressure_terms"]) == len(code)
        assert {tuple(map(int, t["word"])) for t in menu["pressure_terms"]} == code
        s = Q(menu["s"])
        assert s == (Q(21, 50) if maximum == 3 else Q(23, 50))
        exponent = 2*s
        pressure = half_pressure = Q(0)
        lipschitz = []
        for term in menu["pressure_terms"]:
            word = tuple(map(int, term["word"]))
            assert state_empty(word) and contains(I, image(I, word))
            assert contains(B, image(B, word[::-1]))
            matrix = continuants(word)
            assert list(matrix) == term["cf_matrix"]
            p, pp, q, qp = matrix
            assert abs(p*qp - pp*q) == 1
            # Independent direct recursive values agree at three tail points.
            for x in (*I, sum(I)/2):
                assert evaluate(word, x) == (p+pp*x)/(q+qp*x)
            g = 1/(q+Q(qp, 4))
            assert Q(term["sqrt_lipschitz"]) == g
            assert Q(term["lipschitz"]) == g*g and 0 < g < 1
            bound = Q(term["lipschitz_to_s_upper"])
            assert 0 < bound < 1
            assert (bound**exponent.denominator >= g**exponent.numerator)
            scale = report["power_outer_denominator"]
            assert (bound*scale).denominator == 1
            assert (bound-Q(1, scale))**exponent.denominator < g**exponent.numerator
            pressure += bound
            half_pressure += g
            lipschitz.append(g*g)
            checked_powers += 1
        assert Q(menu["pressure_upper_exact"]) == pressure < 1
        assert Q(menu["half_pressure_exact"]) == half_pressure < 1
        assert Q(menu["minimum_lipschitz"]) == min(lipschitz) > 0
        assert Q(menu["maximum_lipschitz"]) == max(lipschitz) < 1
        assert Q(menu["upper_box_dimension_bound"]) == s < Q(1, 2)
        assert Q(menu["sum_upper_box_dimension_bound"]) == 2*s < 1
    return {"word_factorizations_checked": checked_words,
            "integer_power_bounds_checked": checked_powers}



ROUND = 10**12


def root_power_lower(value, numerator, denominator):
    """Certified floor(value**(numerator/denominator), 10^-12)."""
    assert 0 < value < 1 and numerator > denominator > 0
    target = ROUND**denominator*value.numerator**numerator
    multiplier = value.denominator**numerator
    lo, hi = 0, ROUND
    while lo < hi:
        mid = (lo+hi+1)//2
        if mid**denominator*multiplier <= target:
            lo = mid
        else:
            hi = mid-1
    assert lo**denominator*multiplier <= target < (lo+1)**denominator*multiplier
    return Q(lo, ROUND)


def common_one():
    """Lower pressure with full join checks on 1 q 111."""
    words = {(1,)} | {
        q + (1, 1, 1) for n in range(5) for q in product((1, 2, 3), repeat=n)
        if legal((1,) + q + (1, 1, 1))
    }
    code = sorted(w for w in words if not any(w[:i] in words for i in range(1, len(w))))
    assert len(words) == 92 and len(code) == 40
    for w in words:
        while w:
            head, = [v for v in code if w[:len(v)] == v]
            w = w[len(head):]
    assert all(w[-1] == 1 and legal((1,) + w) for w in code)
    intervals = sorted(image(I, w) for w in code)
    assert all(contains(I, x) for x in intervals)
    gap = min(y[0]-x[1] for x, y in zip(intervals, intervals[1:]))
    assert gap == Q(311, 4040809)
    lower = Q(0)
    for u, v in product(code, repeat=2):
        assert legal((1,) + u + v)
        p, pp, d, c = continuants(u + v)
        assert abs(p*c-pp*d) == 1 and d > 1 and c > 0
        lower += root_power_lower(1/(d+c*I[1]), 51, 50)
    assert lower == Q(256606680351, 250000000000) > 1
    return dict(words=len(words), code=[''.join(map(str, w)) for w in code],
                gap=str(gap), terms=len(code)**2, s="51/100", lower=str(lower))
