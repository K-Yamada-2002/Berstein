"""Extend the three binary trees by uniform forcing of longer or shorter blocks."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import json
import verify as base
from verify import B, CASES, DIGITS, H, L, P, T, V, box, end_box, height, matrix

HERE = Path(__file__).resolve().parent
FOUR = P, B, "331213", "31213"
THREE = "3", "3123", B
Z = Q("0.2654"), Q("0.30625")


def reset():
    # The new context 31213 satisfies the very same first-difference rule.
    contexts = {d+P for d in DIGITS} | {"31213"}
    for context in contexts:
        for block in FOUR:
            assert (context+block)[-5:] in contexts
    for digit in DIGITS:
        assert (digit+"3"+B) in contexts
    banned = set(base.deviations())
    for target, maximize in ((T, True), (L, False)):
        stem, cycle = target
        word = stem+cycle*3
        for i in range(len(stem)+5+len(cycle)):
            for d in DIGITS:
                if d == word[i]:
                    continue
                better = (d < word[i]) == (maximize != bool(i % 2))
                if better:
                    assert ("31213"+word[:i]+d)[-6:] in banned
    assert Z[0] < end_box(L)[0] and end_box(T)[1] < Z[1]


def system(letters):
    # Prove disjoint images, true invariance, and invariance on the larger box.
    assert all(w.endswith("3") for w in letters)
    for w in letters:
        a, b = box(w, Z)
        assert Z[0] <= a < b <= Z[1]
        for tail in (T, L):
            if tail == T and w in (P, B):
                continue  # F_P(t)=t and F_B(t)=ell
            if tail == L and w == "3":
                assert w+B == P
                continue  # F_3(ell)=t
            lo, hi = box(w, end_box(tail))
            assert end_box(L)[1] < lo <= hi < end_box(T)[0]
    images = sorted(box(w, Z) for w in letters)
    assert all(a[1] < b[0] for a, b in zip(images, images[1:]))


def force_block(u, v, letters, goal):
    # With the indicated common prefix already forced, compare the two
    # arms to z, dividing by the absolute derivative on the second arm.
    target = box(goal, Z)
    z = sum(target)/2
    _, _, c, d = matrix(u)
    _, _, e, h = matrix(v)
    factors = sorted(((e*x+h)/(c*x+d))**2 for x in box(P, Z))
    rlo, rhi = box("3", (Q(0), Q(1)))
    assert len(u) % 2 == len(v) % 2

    def bounds(interval, side):
        ends = []
        for high, q in enumerate(interval):
            r = rlo if high else rhi
            value = (q-z)*(1+r*z)/(1+r*q)
            if side == 0:
                value *= factors[int(bool(high) == (value > 0))]
            ends.append(value)
        return ends

    lo, hi = [sum(bounds(target, side)[j] for side in (0, 1)) for j in (0, 1)]
    assert lo < 0 < hi

    @cache
    def arm(w, side):
        a, b = box(w)
        if letters == FOUR:
            a, b = max(a, Z[0]), min(b, Z[1])
        # All four longer blocks preserve a reset context in rows 1 and 2.
        # In row 3 only use the reset after B following any final 3.
        for word in FOUR if letters == FOUR else (B,):
            if w.startswith(word):
                x, y = box(word, Z)
                a, b = max(a, x), min(b, y)
        if a > b:
            return None
        return bounds((a, b), side)

    pairs = [("", "")]
    checked = hits = depth = 0
    while pairs:
        x, y = pairs.pop()
        checked += 1
        depth = max(depth, len(x), len(y))
        if x.startswith(goal) and y.startswith(goal):
            hits += 1
            continue
        left, right = arm(x, 0), arm(y, 1)
        if left is None or right is None:
            continue
        if left[1]+right[1] < lo or left[0]+right[0] > hi:
            continue
        assert depth <= 12 and checked < 2000, (u, v, goal, x, y)
        for digit in DIGITS:
            pairs.append((x+digit, y) if len(x) <= len(y) else (x, y+digit))
    assert hits > 0
    return dict(checked=checked, depth=depth, matched=hits)


def membership(u, v, letters):
    # Finite suffix closure with all possible exits to the periodic tails.
    x, y = u+P, v+P
    center = x[:8][::-1]+"3"+y[:8]
    windows = {center[j:j+9] for j in range(9) if j != 4}
    todo, seen = [x, y], set()

    def collect(w):
        windows.update(w[j:j+9] for j in range(len(w)-8))

    while todo:
        w = todo.pop()
        collect(w)
        last = w[-8:]
        if last in seen:
            continue
        seen.add(last)
        todo.extend(last+a for a in letters)
        for stem, cycle in (T, H, V):
            cut = cycle*4+("33" if cycle == P else "")
            assert cut.endswith("1333")
            collect(last+stem+cut+"2"*9)
    top = max(height(w, 4)[1] for w in windows)
    assert top < Q("4.08")
    return dict(suffixes=len(seen), windows=len(windows), upper=str(top))

def dimension(letters):
    if letters == FOUR:
        rho = Q("0.2655")
        low, high = Q(112, 629), Q(427, 2398)
        weights = [243222, 372037, 152094, 232653]
        costs = [243214, 372029, 152092, 232651]
        assert Q("0.17806") < low < high < Q("0.17807")
    else:
        assert letters == THREE
        rho = Q("0.3028")
        low, high = Q(514, 2147), Q(159, 664)
        weights = [564360, 171019, 264636]
        costs = [564288, 170967, 264723]
        assert Q("0.2394") < low < high < Q("0.23946")
    assert sum(weights) > 10**6 > sum(costs)
    assert len(weights) == len(costs) == len(letters)
    for w, m, n in zip(letters, weights, costs):
        a, b, c, d = matrix(w)
        assert abs(a*d-b*c) == 1
        x, y = Z
        ratio = ((1+x)/(1+y))**2/(c*y+d)**2
        assert ratio > Q(1, 50000 if letters == FOUR else 2000)
        if w == B:
            assert ratio > Q(1, 300)
        l, h = sorted(((1+rho*x)/(c*x+d+rho*(a*x+b)))**2 for x in Z)
        assert 0 < l <= h < 1
        assert l**low.numerator > Q(m, 10**6)**low.denominator
        assert h**high.numerator < Q(n, 10**6)**high.denominator
    return dict(letters=letters, rho=str(rho), lower=str(low), upper=str(high),
                weights=weights, costs=costs)


def replay():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    original = json.loads((HERE/"verification.json").read_text())
    assert [base.verify(*c) for c in CASES] == original["gap_families"]
    assert base.deviations() == original["deviations"]
    reset()
    for letters in FOUR, THREE:
        system(letters)
    results = []
    for index, (_, _, u, v) in enumerate(CASES):
        letters = FOUR if index < 2 else THREE
        forced = {a: force_block(u, v, letters, a) for a in letters}
        results.append(dict(prefixes=[u, v], forced=forced, membership=membership(u, v, letters)))
    return dict(dimensions=[dimension(letters) for letters in (FOUR, THREE)], families=results)


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2))
