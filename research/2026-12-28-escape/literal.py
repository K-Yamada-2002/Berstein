"""Independent digit-word bound and a comparison with the path graph."""
from collections import defaultdict, deque
from fractions import Fraction as F
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = 2**256
ROUNDS = 192
# Additional bans in the ordinary rooted words, including the entry.
OLD = ('3211213112313', '3211312112313', '23132113121123',
       '33132113121123', '231321121311231', '331321121311231')
NEW = ('21321121311231213',) + tuple(
    pre + '2113121123121' for pre in ('111213', '21213', '31213'))


def graph(new=NEW):
    base = json.loads((HERE.parent / '2026-12-20-width/hazel.json').read_text())
    bans = tuple(base['bans']) + OLD + new
    prefixes = {w[:i] for w in bans for i in range(len(w))}

    def move(s, d):
        u = s + d
        if u.endswith(bans):
            return None
        return max((v for v in prefixes if u.endswith(v)), key=len)

    def read(w):
        s = ''
        for d in w:
            s = move(s, d)
            assert s is not None
        return s

    roots = [read(w) for w in ('111111', '1231')]
    reachable = list(dict.fromkeys(roots))
    edges = []
    for s in reachable:
        for d in '123':
            j = move(s, d)
            if j is not None:
                if j not in reachable:
                    reachable.append(j)
                edges.append((s, int(d), j))
    return roots, reachable, edges


def height(roots, edges):
    out = defaultdict(list)
    for s, d, t in edges:
        out['f'+s].append((d, 'f'+t))
        out['r'+t].append((d, 'r'+s))
    stems = ['111111', '1231']
    for i, x in enumerate(stems):
        s = 'r' + roots[i]
        w = x[::-1] + '3' + stems[1-i]
        for j, d in enumerate(w):
            t = 'f' + roots[1-i] if j+1 == len(w) else ('cross', i, j)
            out[s].append((int(d), t))
            s = t

    def step(d, x):
        l, h = x
        return Q*Q//(d*Q+h), (Q*Q+d*Q+l-1)//(d*Q+l)

    def prepend(w, x):
        for d in reversed(w):
            x = step(int(d), x)
        return x

    values = dict.fromkeys(out, (0, Q))
    for _ in range(ROUNDS):
        nxt = {}
        for v, allowed in out.items():
            sub = [step(d, values[t]) for d, t in allowed if t in values]
            if sub:
                nxt[v] = min(x for x, _ in sub), max(y for _, y in sub)
        values = nxt

    candidates = [(3*Q+values['r'+s][1]+values['f'+t][1], s, t)
                  for s, d, t in edges if d == 3
                  and 'r'+s in values and 'f'+t in values]
    fixed = (3*Q + prepend('213111111', values['f'+roots[0]])[1]
             + prepend('1', values['f'+roots[1]])[1])
    top, s, t = max(candidates)
    assert 4*Q < fixed < top
    assert F(top, Q) < F('4.311796826658474685')
    return dict(rounds=ROUNDS, denominator=Q, arm_upper=top,
                fixed_upper=fixed, source=s, target=t, triples=len(candidates))


def equivalent(roots, edges, rules=None):
    # Compare finite rooted words, even when the first differing word
    # would lie across the last digits of a fixed stem.
    from guard import machine, q, RULES
    nodes, paths = machine(q.chart_data(), RULES if rules is None else rules)
    a, b = {}, {}
    for i, d, j in paths:
        assert (i, d) not in a
        a[i, d] = j
    for i, d, j in edges:
        assert (i, d) not in b
        b[i, d] = j
    todo = deque([(1, roots[0]), (32, roots[1])])
    seen = set(todo)
    n = 0
    while todo:
        i, j = todo.popleft()
        for d in (1, 2, 3):
            u, v = a.get((i, d)), b.get((j, d))
            assert (u is None) == (v is None), (nodes[i], j, d, u, v)
            if u is not None:
                n += 1
                if (u, v) not in seen:
                    seen.add((u, v))
                    todo.append((u, v))
    return dict(paired_states=len(seen), transitions=n)


def audit(new=NEW, rules=None):
    roots, nodes, edges = graph(new)
    return dict(roots=roots, extra=OLD+new, states=len(nodes), edges=len(edges),
                bound=height(roots, edges), comparison=equivalent(roots, edges, rules))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    print(json.dumps(audit(), indent=2))
