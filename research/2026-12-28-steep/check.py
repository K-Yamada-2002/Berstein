"""Rational upper and lower pressure tests with short continuant histories.

Everything needed to replay the inequalities is in this file and the listed
parameters. A real power only proposes an integer, both sides are checked.
"""
from collections import deque
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import gcd
import json
from pathlib import Path


if not __debug__:
    raise SystemExit("enable assertions")
HERE = Path(__file__).resolve().parent
UNIT = 10**11
ALPHABET = {3: "123", 4: "1234"}
J = {3: (F(5, 19), F(19, 24)), 4: (F(1, 5), F(5, 6))}


@lru_cache(None)
def hull(w, letters):
    x, y = J[letters]
    for a in reversed(w):
        x, y = 1/(int(a)+y), 1/(int(a)+x)
    return x, y


def height(w, i, letters=3):
    a, b = hull(w[:i][::-1], letters)
    c, d = hull(w[i+1:], letters)
    return int(w[i])+a+c, int(w[i])+b+d


def guards(q, letters, radius, inside):
    """Ternary subshift certifying strict heights, or necessary exclusions."""
    assert not inside or letters == 3
    lo, hi = J[letters]
    assert 2+2*hi < 4 < q
    for a in ALPHABET[letters]:
        x, y = hull(a, letters)
        assert lo <= x < y <= hi
    caps = []
    banned = set()
    for center in range(letters, 2, -1):
        todo = [("", "")]
        while todo:
            a, b = todo.pop()
            w = a[::-1]+str(center)+b
            if any(w[i:j] in banned for i in range(len(w))
                   for j in range(i+1, len(w)+1)):
                continue
            x, y = hull(a, letters), hull(b, letters)
            low, high = center+x[0]+y[0], center+x[1]+y[1]
            if high < q:
                caps.append(high)
                continue
            if low > q or min(len(a), len(b)) == radius:
                if inside or low > q:
                    banned.update((w, w[::-1]))
                continue
            left = len(b) == radius or (
                len(a) < radius and x[1]-x[0] > y[1]-y[0])
            for digit in ALPHABET[letters]:
                todo.append((a+digit, b) if left else (a, b+digit))
    reduced = {w for w in banned if not any(
        w[i:j] in banned for i in range(len(w)) for j in range(i+1, len(w)+1)
        if i or j != len(w))}
    if inside:
        assert caps and max(caps) < q
    else:
        for w in reduced:
            assert any(height(w, i, letters)[0] > q for i in range(len(w)))
    return reduced, max(caps) if inside else None


class Machine:
    def __init__(self, forbidden, letters):
        prefixes = [""]+sorted({w[:i] for w in forbidden for i in range(1, len(w))})
        ids = {p: i for i, p in enumerate(prefixes)}
        self.edges = []
        for p in prefixes:
            row = {}
            for digit in ALPHABET[letters]:
                w = p+digit
                if any(w[i:] in forbidden for i in range(len(w))):
                    continue
                row[digit] = next(ids[w[i:]] for i in range(len(w)+1)
                                  if w[i:] in ids)
            self.edges.append(row)

    def follow(self, w):
        i = 0
        for a in w:
            i = self.edges[i][a]
        return i

    def exitable(self):
        # From the chosen state, reach a state looping on a 2.
        dist = {i: 0 for i, row in enumerate(self.edges) if row.get("2") == i}
        while True:
            more = {i: 1+min(dist[j] for j in row.values() if j in dist)
                    for i, row in enumerate(self.edges)
                    if i not in dist and any(j in dist for j in row.values())}
            if not more:
                return dist
            dist.update(more)


def change(matrix, digit, left):
    # Remaining equation y=(a*x+b)/(c*x+d).
    a, b, c, d = matrix
    k = int(digit)
    v = (b, a+k*b, d, c+k*d) if left else (c-k*a, d-k*b, a, b)
    return tuple(-i for i in v) if next(i for i in v if i) < 0 else v


@lru_cache(None)
def possible(matrix, letters):
    a, b, c, d = matrix
    values = []
    for x in J[letters]:
        i, j = x.as_integer_ratio()
        for y in J[letters]:
            k, l = y.as_integer_ratio()
            values.append((c*i+d*j)*k-(a*i+b*j)*l)
    return min(values) <= 0 <= max(values)


def relation(q, center, machine, letters, entrance=None):
    n = q.denominator
    form = (n, center*n-q.numerator, 0, -n)
    left, right = entrance or ("", "")
    for side, word in enumerate((left, right)):
        for a in word:
            form = change(form, a, side == 0)
    if not possible(form, letters):
        assert entrance is None
        return [], {}
    exits = machine.exitable() if entrance else None
    root = (form, machine.follow(left), machine.follow(right))
    if exits is not None:
        assert root[1] in exits and root[2] in exits
    states = [root]
    ids = {root: 0}
    graph = []
    for form, i, j in states:
        a, b, c, d = form
        assert abs(a*d-b*c) == n*n
        take = abs(c+2*d) < 2*n
        row = []
        for digit, k in machine.edges[i if take else j].items():
            if exits is not None and k not in exits:
                continue
            t = change(form, digit, take)
            if not possible(t, letters):
                continue
            w = (t, k, j) if take else (t, i, k)
            if w not in ids:
                ids[w] = len(states)
                states.append(w)
            row.append((ids[w], int(not take), digit))
        graph.append(row)
        if len(states) > 45000:
            raise RuntimeError("state budget exhausted")
    return graph, dict(reached=len(graph), forms=len({t for t, _, _ in states}),
                       exit_bound=max(exits.values()) if exits else None)


def accessible(machine, with_exits):
    exits = machine.exitable() if with_exits else None
    order, ids, rows = [0], {0: 0}, []
    for i in order:
        row = []
        for digit, j in machine.edges[i].items():
            if exits is not None and j not in exits:
                continue
            if j not in ids:
                ids[j] = len(order)
                order.append(j)
            row.append((ids[j], 0, digit))
        rows.append(row)
    return rows


def live(graph):
    back = [[] for _ in graph]
    degree = [len(row) for row in graph]
    for i, row in enumerate(graph):
        for j, _, _ in row:
            back[j].append(i)
    dying = deque(i for i, x in enumerate(degree) if not x)
    while dying:
        for i in back[dying.popleft()]:
            degree[i] -= 1
            if not degree[i]:
                dying.append(i)
    ids = {i: j for j, i in enumerate(k for k, d in enumerate(degree) if d)}
    if ids:
        assert ids[0] == 0
    return [[(ids[j], h, a) for j, h, a in graph[i] if j in ids] for i in ids]


@lru_cache(None)
def retain(word, threshold):
    # Most recent digit first. Stop at a lower bound on the continuant.
    a, b = 0, 1
    for j, d in enumerate(word):
        a, b = b, a+int(d)*b
        if b >= threshold:
            return word[:j+1]
    return word


@lru_cache(None)
def weight(history, digit, power, upper, letters):
    x, y = hull(history, letters)
    value = 1/(int(digit)+(x if upper else y))
    a, b = value.as_integer_ratio()
    m, n = power.as_integer_ratio()
    g = int(UNIT*float(value)**float(power))
    scale, goal = b**m, UNIT**n*a**m
    while g**n*scale > goal:
        g -= 1
    while (g+1)**n*scale <= goal:
        g += 1
    assert 0 < g and g**n*scale <= goal < (g+1)**n*scale
    return g+int(upper)


def weighted(graph, threshold, power, upper, letters):
    order = [(0, "", "")]
    ids = {order[0]: 0}
    result = []
    for i, a, b in order:
        row = []
        for j, h, d in graph[i]:
            history = b if h else a
            v = retain(d+history, threshold)
            target = (j, a, v) if h else (j, v, b)
            if target not in ids:
                ids[target] = len(order)
                order.append(target)
            row.append((ids[target], weight(history, d, power, upper, letters)))
        assert row
        result.append(row)
        if len(order) > 150000:
            raise RuntimeError("history budget exhausted")
    return result


def pressure(graph, threshold, power, upper, letters):
    assert graph and 0 < power < 2
    g = weighted(graph, threshold, power, upper, letters)
    v = [10**35]*len(g)
    for n in range(701):
        w = [sum(v[j]*c for j, c in row) for row in g]
        if upper:
            gap = min(UNIT*x-y for x, y in zip(v, w))
        else:
            gap = min(y-UNIT*x for x, y in zip(v, w))
        if gap > 0 and min(v) > 0:
            # Re-evaluate the signed test before recording its minimum.
            direction = -1 if upper else 1
            for i, row in enumerate(g):
                delta = -UNIT*v[i]
                for j, c in row:
                    delta += c*v[j]
                assert direction*delta >= gap
            return dict(history=threshold, power=str(power), upper=upper,
                        live=len(graph), vertices=len(g), steps=n,
                        slack=str(gap), minimum=str(min(v)))
        v = [(x+y//UNIT)//2 for x, y in zip(v, w)]
        if min(v) <= 0:
            break
    raise ArithmeticError((threshold, str(power), upper, len(g), n, gap))


def evaluate(q, vertical, s, delta, radius, width, entrance):
    assert F("4.1") <= q <= F("4.52")
    assert (2*s-delta < 1) if vertical else (2*s-delta > 1)
    letters = 4 if q >= F("4.49") else 3
    # At 4.5 the dimension lower bound may use a ternary sublanguage.
    single = letters if vertical else 3
    dual = 3 if vertical else letters
    tests = {}
    for label, k, inside in (("arm", single, not vertical),
                             ("paired", dual, vertical)):
        excluded, bound = guards(q, k, radius, inside)
        dfa = Machine(excluded, k)
        result = dict(letters=k, forbidden=sorted(excluded), states=len(dfa.edges),
                      sha256=sha256("\n".join(sorted(excluded)).encode()).hexdigest())
        if bound:
            result.update(cap=str(bound))
        if label == "arm":
            g = live(accessible(dfa, inside))
            result.update(pressure=pressure(g, width, 2*s, vertical, k))
        else:
            if vertical:
                assert entrance and min(map(len, entrance)) >= 2*radius
                u, v = entrance
                word = u[::-1]+"3"+v
                top = max(height(word, i, k)[1]
                          for i in range(len(u)-radius, len(u)+radius+1)
                          if i != len(u))
                assert top < q
                result.update(entrance=entrance, near_cap=str(top))
            else:
                assert not entrance
            result["equations"] = {}
            for center in range(3, k+1):
                g, info = relation(q, center, dfa, k, entrance)
                g = live(g)
                if g:
                    info["pressure"] = pressure(g, width, delta, not vertical, k)
                else:
                    assert not vertical
                    info["empty"] = True
                result["equations"][str(center)] = info
        tests[label] = result
    return dict(q=str(q), vertical=vertical, radius=radius, s=str(s),
                delta=str(delta), exponent=str(2*s-delta), **tests)


def run():
    targets = []
    for line in (HERE/"targets.txt").read_text().splitlines():
        q, s, d, h, u, v = line.split()
        assert (u == "-") == (v == "-")
        targets.append(evaluate(F(q), u != "-", F(s), F(d), 4, int(h),
                                None if u == "-" else (u, v)))
    expected = sorted(F(p, k) for k in range(1, 11) for p in range(4*k, 5*k)
                      if gcd(p, k) == 1 and 41*k <= 10*p and 25*p <= 113*k)
    assert [F(t["q"]) for t in targets] == expected
    assert len(targets) == 16 and sum(t["vertical"] for t in targets) == 11
    return targets


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
