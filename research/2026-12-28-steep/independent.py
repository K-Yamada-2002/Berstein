"""Read only proposed rational bounds, bans and entrances from verification.json."""
from fractions import Fraction
from functools import cache
from itertools import product
import json
from pathlib import Path


if not __debug__:
    raise SystemExit("enable assertions")

F = Fraction
SCALE = 1 << 32
HERE = Path(__file__).resolve().parent
HULL = {3: ((5, 19), (19, 24)), 4: ((1, 5), (5, 6))}
DIGITS = {k: tuple(range(1, k+1)) for k in (3, 4)}


@cache
def matrix(word):
    a, b, c, d = 1, 0, 0, 1
    for t in word:
        a, b, c, d = b, a+t*b, d, c+t*d
    assert a*d-b*c == (-1)**len(word)
    return a, b, c, d


@cache
def interval(word, alphabet):
    a, b, c, d = matrix(word)
    x, y = sorted(F(a*i+b*j, c*i+d*j) for i, j in HULL[alphabet])
    return x, y


def val(word, i, alphabet, upper):
    return (word[i]+interval(word[:i][::-1], alphabet)[upper]
            + interval(word[i+1:], alphabet)[upper])


def guard(q, alphabet, banned, lower_test):
    # For a lower pressure test, ALL permitted nine-letter words
    # centered at 3 must be strictly safe with unconstrained ternary tails.
    assert banned
    if not lower_test:
        for word in banned:
            assert max(val(word, i, alphabet, 0) for i in range(len(word))) > q
        return None
    assert alphabet == 3
    assert all(1 <= len(word) <= 9 for word in banned)
    sizes = {len(w) for w in banned}
    keep = []
    for side_digits in product(DIGITS[3], repeat=8):
        w = side_digits[:4]+(3,)+side_digits[4:]
        if any(w[i:i+n] in banned for n in sizes for i in range(10-n)):
            continue
        keep.append(val(w, 4, 3, 1))
    assert keep and max(keep) < q
    return [len(keep), str(max(keep))]


def machine(banned, alphabet, lower_test):
    # States contain every nonempty remaining suffix of a possible ban.
    rows = []
    first = frozenset()
    states = [first]
    ids = {first: 0}
    for s in states:
        row = {}
        for a in DIGITS[alphabet]:
            nxt = frozenset(w[1:] for w in banned | s if w[0] == a)
            if () in nxt:
                continue
            if nxt not in ids:
                ids[nxt] = len(states)
                states.append(nxt)
            row[a] = ids[nxt]
        rows.append(row)
    if lower_test:
        allowed = {i for i, row in enumerate(rows) if row.get(2) == i}
        old = None
        while allowed != old:
            old = allowed
            allowed = allowed | {i for i, row in enumerate(rows)
                                 if set(row.values()) & allowed}
        assert 0 in allowed
        rows = [{a: j for a, j in row.items() if j in allowed} for row in rows]
    return rows


def transform(t, k, left):
    # F(x,y)=a*x*y+b*x+c*y+d.
    a, b, c, d = t
    z = (c, d, a+k*c, b+k*d) if left else (b, a+k*b, d, c+k*d)
    return min(z, tuple(-x for x in z))


@cache
def crosses(t, alphabet):
    a, b, c, d = t
    corners = [(a*i+c*j)*u+(b*i+d*j)*v for (i, j), (u, v)
               in product(HULL[alphabet], repeat=2)]
    return min(corners) <= 0 <= max(corners)


def paths(machine, alphabet, equation):
    if equation is None:
        yield from single(machine)
        return
    q, center, arms = equation
    n = q.denominator
    t = 0, n, n, (center*n-q.numerator)
    pos = [0, 0]
    for h, arm in enumerate(arms):
        for k in arm:
            t = transform(t, k, h == 0)
            pos[h] = machine[pos[h]][k]
    if not crosses(t, alphabet):
        return
    start = (tuple(pos), t)
    order, states = [start], {start: 0}
    for (i, j), t in order:
        a, b, c, d = t
        assert abs(a*d-b*c) == n*n
        # Compare the partial derivatives at the center of the unit square.
        left = abs(a+2*b) >= abs(a+2*c)
        row = []
        for k, dest in machine[i if left else j].items():
            z = transform(t, k, left)
            if not crosses(z, alphabet):
                continue
            state = ((dest, j) if left else (i, dest), z)
            if state not in states:
                states[state] = len(order)
                order.append(state)
            row.append((states[state], k if left else 0))
        yield row
        if len(states) > 60000:
            raise RuntimeError("exhaustion not reached")


def single(machine):
    order, ids = [0], {0: 0}
    for i in order:
        row = []
        for k, j in machine[i].items():
            if j not in ids:
                ids[j] = len(order)
                order.append(j)
            row.append((ids[j], k))
        yield row


def surviving(graph):
    alive = set(range(len(graph)))
    while True:
        new = {i for i in alive if any(j in alive for j, _ in graph[i])}
        if new == alive:
            break
        alive = new
    assert not alive or 0 in alive
    return {i: [(j, d) for j, d in graph[i] if j in alive] for i in alive}


@cache
def scale(word, d, exponent, lower):
    # Unrestricted terminal ratio in [0,1], and the LEFT projection only.
    a, b, c, e = matrix(word)
    x, y = sorted((F(b, e), F(a+b, c+e)))
    u = 1/(d+(y if lower else x))
    p, q = (2*exponent).as_integer_ratio()
    target = (SCALE**q)*u.numerator**p
    den = u.denominator**p
    low = int(SCALE*float(u)**float(2*exponent))
    assert low > 0 and low**q*den <= target <= (low+1)**q*den
    return low if lower else low+1


@cache
def history(word, length):
    # Retain until the cylinder width on [0,1] is <= 1/length.
    while len(word) >= 2:
        _, _, c, d = matrix(word[:-1])
        if d*(c+d) < length:
            break
        word = word[:-1]
    return word


def pressure(rows, exponent, lower, length):
    if not rows:
        assert not lower
        return {"empty": True}
    start = (0, ())
    ids = {start: 0}
    order = [start]
    graph = []
    for i, word in order:
        line = []
        for j, k in rows[i]:
            if k:
                w = scale(word, k, exponent, lower)
                new = (j, history((k,)+word, length))
            else:
                w, new = SCALE, (j, word)
            if new not in ids:
                ids[new] = len(order)
                order.append(new)
            line.append((ids[new], w))
        graph.append(line)
        if len(order) > 95000:
            raise RuntimeError("graph too large")
    n = len(graph)
    # Lazified iteration with a different mixing weight.
    v = [1 << 150]*n
    for step in range(512):
        total = [0]*n
        for i, edges in enumerate(graph):
            for j, w in edges:
                total[i] += w*v[j]
        if lower:
            gap = min(t-SCALE*x for t, x in zip(total, v))
        else:
            gap = min(SCALE*x-t for t, x in zip(total, v))
        if gap > 0:
            assert min(v) > 0
            return dict(alive=len(rows), enriched=n, minimum=str(gap), steps=step)
        v = [(x+3*(t >> 32)) >> 2 for x, t in zip(v, total)]
    raise ArithmeticError((str(exponent), lower, n, step, gap))


def digits(text):
    return tuple(map(int, text))


def inspect(record):
    q = F(record["q"])
    s, delta = F(record["s"]), F(record["delta"])
    assert 0 < s < 1 and 0 < delta < 1
    assert 2*s-delta == F(record["exponent"]) != 1
    vertical = 2*s-delta < 1
    assert vertical == record["vertical"]
    result = dict(q=str(q))
    for name in ["arm", "paired"]:
        lower = (name == "paired") == vertical
        source = record[name]
        order = source["letters"]
        assert order == (3 if lower or q < F("4.49") else 4)
        banned = {digits(w) for w in source["forbidden"]}
        assert all(w and set(w) <= set(DIGITS[order]) for w in banned)
        checked = guard(q, order, banned, lower)
        if lower:
            result["windows"] = checked
        dfa = machine(banned, order, lower)
        area = 1350 if q == F(33, 8) else 450
        if name == "arm":
            rows = surviving(list(paths(dfa, order, None)))
            result["arm"] = pressure(rows, s, lower, area)
            continue
        arms = (), ()
        if lower:
            arms = tuple(map(digits, source["entrance"]))
            u, v = arms
            assert min(len(u), len(v)) >= 8
            w = u[::-1]+(3,)+v
            worst = max(val(w, i, 3, 1) for i in range(len(u)-4, len(u)+5)
                        if i != len(u))
            assert worst < q
            result["near"] = str(worst)
        for center in range(3, order+1):
            eq = q, center, arms
            rows = surviving(list(paths(dfa, order, eq)))
            result[str(center)] = pressure(rows, delta, lower, area)
    return result


def run():
    proposal = json.loads((HERE/"verification.json").read_text())
    answers = {}
    for row in proposal:
        q = F(row["q"])
        assert q not in answers
        answers[q] = inspect(row)
    expected = {F(p, b) for b in range(1, 11) for p in range(1, 46)
                if F("4.1") <= F(p, b) <= F("4.52")}
    assert len(expected) == 16 and set(answers) == expected
    return [answers[q] for q in sorted(answers)]


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
