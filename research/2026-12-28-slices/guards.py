"""Strict cut margins and compressed weights for the two alphabet ranges."""
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache
import json

UNIT = 10**12
BANS = ("14", "41", "24", "42", "343", "31313")


def power_upper(multiplier, power=8, root=25):
    """Ceiling of UNIT * multiplier**(-power/root)."""
    lo, hi = 0, UNIT
    target = UNIT**root * multiplier.denominator**power
    factor = multiplier.numerator**power
    while hi - lo > 1:
        c = (lo + hi) // 2
        if c**root * factor >= target:
            hi = c
        else:
            lo = c
    assert lo**root * factor < target <= hi**root * factor
    return hi


def fan(xs, alphabet):
    total = 0
    for word in xs:
        a, b = Q(1, alphabet + 1), 1
        for d in map(int, word):
            a, b = b, a + d*b
        total += power_upper(b)
    assert total < UNIT
    return total


def verify(alphabet):
    small = alphabet == 3
    digits = "123" if small else "1234"
    domain = (Q(263, 1000), Q(792, 1000)) if small else (Q(1, 5), Q(5, 6))
    threshold = Q("4.082" if small else "4.49")

    @lru_cache(None)
    def span(word):
        # Evaluate separately at both endpoints, in reverse reading order.
        a, b = domain
        for k in map(int, reversed(word)):
            a, b = 1/(k+b), 1/(k+a)
        return a, b

    assert domain[0] <= span(digits[-1])[0]
    assert span("1")[1] <= domain[1]
    for a, b in zip(digits, digits[1:]):
        assert span(a)[0] > span(b)[1]

    if not small:
        # Necessary exclusions at the four-letter ceiling.
        limit = Q("4.52173")
        assert 4 + span("2")[0] + domain[0] > limit
        assert 4 + 2*span("3")[0] > limit
        assert 3 + 2*span("13")[0] > limit
        r = min(span(w)[0] for w in ("3", "43", "44"))
        assert 4 + span("3")[0] + r == Q(310, 69) > threshold

    widths, caps = [], {}
    pad = "2"*60

    def test_bridge(word, known=False):
        cap = 2 + 2*domain[1]
        for i, d in enumerate(word):
            if d == "3":
                for last in ("3", "4") if known else ("",):
                    left = span(word[:i][::-1]+last)[1]
                    right = span(word[i+1:]+pad)[1]
                    cap = max(cap, 3 + left + right)
        assert cap < threshold
        caps[word or "empty"] = cap
        return span(word+pad)

    # Nonadjacent choices.
    for pair, bridge in [("13", "")] + ([] if small else [("14", ""), ("24", "3")]):
        l, h = test_bridge(bridge, "4" in pair)
        widths.extend([span(pair[0])[0] - h, l - span(pair[1])[1]])

    tests = [
        ("12", "1133", ("113",)),
        ("12", "23111", ("231",)),
    ]
    if small:
        tests += [("23", "2133", ("213",)), ("23", "331", ("331",))]
        fans = [("113", "231"), ("213", "331")]
    else:
        tests += [("23", "21312", ("2131",)), ("23", "331", ("33", "34")),
                  ("34", "31312", ("31312",))]
        fans = [("113", "231"), ("2131", "33"), ("2131", "34"),
                ("2131", "331312", "344"), ("31312", "4")]
    count = 0
    for pair, w, forced in tests:
        l, h = test_bridge(w, "4" in pair)
        assert w[0] in pair
        high = w[0] == pair[0]
        widths.append(l - span(pair[1])[1] if high else span(pair[0])[0] - h)
        for tail in product(digits, repeat=len(forced[0])-1):
            word = w[0] + "".join(tail)
            if word in forced or (not small and any(b in word for b in BANS)):
                continue
            a, b = span(word)
            widths.append(a - h if high else l - b)
            count += 1
    assert min(widths) > 0
    return {
        "alphabet": alphabet,
        "tested_inside_child": count,
        "minimum_separation_floor": int(UNIT * min(widths)),
        "minimum_height_slack_floor": int(UNIT * (threshold - max(caps.values()))),
        "fan_ceilings": {" ".join(w): fan(w, alphabet) for w in fans},
    }


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    rows = [(0, 1)]
    for _ in range(8):
        rows = [(b, a+d*b) for a, b in rows for d in (1, 2)]
    binary_upper = sum(power_upper(b, 9, 8) for _, b in rows)
    assert binary_upper < UNIT
    print(json.dumps({
        "unit": UNIT,
        "binary_upper": binary_upper,
        "ranges": [verify(3), verify(4)],
    }, indent=2))
