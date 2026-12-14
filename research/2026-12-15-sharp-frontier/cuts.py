"""Classify one additional reversal pair, without any word length cutoff."""
from collections import deque
from fractions import Fraction as Q
import json

from verify import BASE, LOW, ROOT, STEMS, selective

BASE17 = set(json.loads((BASE / "verification.json").read_text())["guard"]["bans"])
BASE17 -= {"2213111213", "3121113122"}
PERIOD = "2313"
# Maximal cut, extremal stems, lower decimal, comparison radius, first atom.
STEPS = [
    ("111111312111312", ("1112131111", "12"), "4.343890508839984502", 16, 13),
    ("1111312111312", ("11121311", "12"), "4.343880128404866546", 13, 12),
    ("11312111312", ("111111131211131113123313", "1211131113123313"),
     "4.343866345795115851", 10, 11),
]
# Each triple denotes two outward arms with a common constant continuation.
WITNESSES = [
    ("1111111312", "1211131223", "2"),
    ("1111111312", "1211131223", "3"),
    ("111213111111", "12231323132", "2"),
    ("1111111312", "1211131222", "2"),
]


def legal(w, bans):
    return all(b not in w for b in bans)


def factors(w, length):
    return {min(s, s[::-1]) for i in range(len(w)-length+1)
            for s in (w[i:i+length],)}


def common(words):
    # No common 22-factor implies no possible longer cut.
    sets = [factors(w, 22) for w in words]
    assert not set.intersection(*sets)
    return set.union(*(set.intersection(*(factors(w, n) for w in words))
                       for n in range(1, 22)))


def sample(stems, period, bans):
    # Include every factor up to length 22, including all periodic phases.
    u, v = (s + period*24 for s in stems)
    assert 22 + len(period) <= 24*len(period) and max(map(len, bans)) <= 22
    word = u[::-1]+"3"+v
    assert legal(word, bans)
    return word


def bound(stems, low):
    t = Q(-5, 3), Q(2, 3)
    assert selective.prepend(PERIOD, t) == t and 10*t[1]**2 > t[0]**2
    (a, u), (b, v) = (selective.prepend(w, t) for w in stems)
    x, y = 3+a+b, u+v
    high = low + Q(1, 10**18)
    assert high < x and y < 0 and (x-high)**2 < 10*y*y < (x-low)**2
    return [str(x), str(y)]


def sharp(bans, stems, low, radius):
    m = max(map(len, bans))-1
    assert m <= radius and bans == {b[::-1] for b in bans}
    assert 2+2*selective.TAIL[1] < low
    assert all(selective.TAIL[0] <= 1/(d+t) <= selective.TAIL[1]
               for d in (1, 2, 3) for t in selective.TAIL)
    box = selective.cylinder
    assert box("1")[0] > box("2")[1] and box("2")[0] > box("3")[1]
    visits = 0

    def residual(j, known):
        nonlocal visits
        if known.get(j, "3") != "3":
            return []
        todo, result = [("", "")], []
        while todo:
            u, v = todo.pop()
            visits += 1
            if 3+box(u)[1]+box(v)[1] < low:
                continue
            if len(u) == len(v) == radius:
                result.append((u[:m], v[:m]))
                continue
            left = len(u) <= len(v)
            k = j-1-len(u) if left else j+1+len(v)
            for d in known.get(k, "123"):
                a, b = (u+d, v) if left else (u, v+d)
                word = a[::-1]+"3"+b
                mark = len(a)-j
                parts = (word[:mark], word[mark+1:]) if known and 0 <= mark < len(word) else (word,)
                if all(legal(part, bans) for part in parts):
                    todo.append((a, b))
        return result

    bulk = residual(0, {})
    p, q = (s+PERIOD*24 for s in stems)
    assert set(bulk) == {(p[:m], q[:m]), (q[:m], p[:m])}
    for stem, arm in zip(stems, (p, q)):
        for i in range(m, len(stem)+m+len(PERIOD)):
            order = "321" if i % 2 else "123"
            assert next(d for d in order if legal(arm[:i]+d, bans)) == arm[i]
        assert all(w[::-1] not in arm and len(w) <= radius for w in ROOT)
    known = {0: "3", **{-i: d for i, d in enumerate(ROOT[0], 1)},
             **{i: d for i, d in enumerate(ROOT[1], 1)}}
    for j in range(-radius, radius+1):
        if j:
            assert not residual(j, known)
    return dict(radius=radius, memory=m, survivors=len(bulk), prefixes=sorted(set(bulk)),
                near_positions=2*radius, near_survivors=0, visits=visits)


def compress(bans):
    def prefixes(B):
        return {b[:i] for b in B for i in range(len(b))}

    dead = {s for s in prefixes(bans) if not any(legal(s+d, bans) for d in "123")}
    assert len(dead) == 2
    assert all(not s[::-1].startswith(w) and not w.startswith(s[::-1]) for s in dead for w in ROOT)
    augmented = bans | dead | {s[::-1] for s in dead}
    reduced = {s for s in augmented if not any(t != s and t in s for t in augmented)}
    assert all(not legal(b, reduced) for b in bans)
    P = prefixes(reduced)
    assert all(legal(s, reduced) for s in P)
    sep = "2"*max(map(len, reduced))

    def pad(s):
        # Look for a short literal bridge into a run of twos.
        todo = deque([""])
        while todo:
            w = todo.popleft()
            if legal(s+w+sep, reduced):
                return w
            if len(w) < 4:
                todo.extend(w+d for d in "123")
        raise AssertionError(s)

    pads = [s+pad(s) for s in P]
    assert legal(sep, reduced) and all(legal(x+sep+y[::-1], reduced) for x in pads for y in pads)
    return reduced, dict(dead=sorted(dead), reduced=sorted(reduced),
                         contexts=len(P), padding_pairs=len(P)**2)


def shapes(bans, dead=()):
    # Recreate the two-digit side labels and 12 shape refinements in #86.
    P = sorted({b[:i] for b in bans for i in range(len(b))}, key=len, reverse=True)

    def label(w):
        return next(s for s in P if w.endswith(s)), len(w) % 2, w[-2:]

    def shape(w):
        c, d = 0, 1
        for digit in map(int, w):
            c, d = d, c+digit*d
        return Q(c, d)

    def image(w, interval):
        a, b = interval
        for digit in map(int, reversed(w)):
            a, b = 1/(digit+b), 1/(digit+a)
        return a, b

    J = Q("0.2637"), Q("0.7914")
    reps = {label(""): ""}
    todo = [""]
    for w in todo:
        for digit in "123":
            child = w+digit
            if legal(child, bans) and label(child)[0] not in dead and label(child) not in reps:
                todo.append(child)
                reps[label(child)] = child
    keys = sorted(k for k in reps if len(k[2]) == 2)
    initial = {k: image(max((k[0], k[2]), key=len)[::-1], J) for k in keys}
    seeds = {k: [] for k in keys}
    for w in ("12123121231211", "2123313312111", "1212312123122", "2123313312121",
              "1211", "1311", "1221", "1332", "11", "12", "132", "133", "11111", "1212"):
        k, x = label(w), shape(w)
        if k in initial and initial[k][0] <= x <= initial[k][1]:
            seeds[k].append((x, x))
    boxes = initial
    for _ in range(12):
        children = {k: seeds[k][:] for k in keys}
        for k in keys:
            for digit in "123":
                if legal(reps[k]+digit, bans) and label(reps[k]+digit)[0] not in dead:
                    children[label(reps[k]+digit)].append(image(digit, boxes[k]))
        new = {k: (min(a for a, b in v), max(b for a, b in v)) if v else initial[k]
               for k, v in children.items()}
        assert all(boxes[k][0] <= a <= b <= boxes[k][1] for k, (a, b) in new.items())
        boxes = new
    for w in ROOT:
        a, b = boxes[label(w)]
        assert a <= shape(w) <= b
    left, right = (keys.index(label(w)) for w in ROOT)
    return dict(sides=len(keys), geometry=left*len(keys)+right)


def entry(bans, first, low):
    # Greedy choices give exact extremal prefixes since they admit infinite
    # completions. Enclose the knots and the derivative ratio at the minima.
    minima, maxima = [], []
    derivatives = []
    for arm in ROOT:
        for order, out in (("123", minima), ("321", maxima)):
            w = arm
            for _ in range(10):
                choices = order if len(w) % 2 else order[::-1]
                w += next(d for d in choices if legal(w+d, bans))
            assert legal(w+"2"*max(map(len, bans)), bans)
            out.append(selective.cylinder(w))
            if out is minima:
                c, d = 0, 1
                for k in map(int, arm):
                    c, d = d, c+k*d
                derivatives.append([(c*x+d)**2 for x in selective.cylinder(w[len(arm):])])
    p, q = derivatives
    pitch = Q(509, 500)
    assert pitch**-42 < p[0]/q[1] < p[1]/q[0] < pitch**-41

    def knot(i, side):
        return 3+sum(((64-i)*a[side]+i*b[side])/64 for a, b in zip(minima, maxima))

    assert knot(first, 1) < low < low+Q(1, 10**18) < knot(first+1, 0)
    assert knot(13, 1) < LOW < Q("4.3438983") < knot(14, 0)
    return dict(**shapes(bans), ratio_bin=-42, atoms=[first, 13], first_upper=str(knot(first, 1)),
                end_lower=str(knot(14, 0)), closure="UNKNOWN")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert len(BASE17) == 17 and BASE17 == {w[::-1] for w in BASE17}
    control = shapes(BASE17 | {"2213111213", "3121113122"}, ("21213111",))
    assert control == dict(sides=144, geometry=5344)
    words = []
    for u, v, d in WITNESSES:
        assert 3+selective.cylinder(u)[0]+selective.cylinder(v)[0] > LOW+Q(1, 10**18)
        words.append(sample((u, v), d, BASE17))
    words.append(sample(STEMS, PERIOD, BASE17))
    previous = LOW
    bound(STEMS, LOW)
    results = []
    for cut, stems, decimal, radius, first in STEPS:
        low = Q(decimal)
        assert low+Q(1, 10**18) < previous
        previous = low
        possible = common(words)
        assert possible == set.union(*(factors(cut, n) for n in range(1, len(cut)+1)))
        bans = BASE17 | {cut, cut[::-1]}
        words.append(sample(stems, PERIOD, bans))
        reduced, states = compress(bans)
        results.append(dict(maximal_cut=cut, classes=len(possible), stems=stems,
                            coefficients=bound(stems, low), decimal_floor=decimal,
                            guard=sharp(bans, stems, low, radius), **states,
                            entry=entry(reduced, first, low)))
    print(json.dumps(dict(base=sorted(BASE17), witnesses=WITNESSES, steps=results), indent=2))


if __name__ == "__main__":
    main()
