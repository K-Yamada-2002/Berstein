"""All possible alarm cells, using the full required ending in the height test."""
from collections import Counter, defaultdict
from pathlib import Path
import sys

from bridge import n as previous
import audit_landings as a

d = previous.d
EXTRA = (
    ((32,), "", "3211312112", "2"),
    ((19,), "1", "213112313", ""),
)
RULES = previous.RULES + EXTRA
DELETE = d.three.DELETE


def core_path(c, spec):
    if spec == EXTRA[1]:
        origins, trigger, word, post = spec
        assert origins == (19,) and trigger == "1"
        assert c.adj[19][0] == 21
        return d.plan.core(c, ((21,), "", word, post))
    return d.plan.core(c,spec)


def cases(specs=RULES):
    def digits(w):
        return tuple(map(int, w))
    for n, (src, trigger, text, post) in enumerate(specs):
        yield src, digits(trigger), digits(text), digits(post)


def make_plan(root, dest, specs=RULES):
    c = d.plan.chart(root)
    q = a.Chart(root)
    rules = list(cases(specs))
    # widths() uses only lengths 3..7, and checks for at least
    # five digits left in the supplied word. Append a dummy 1
    # only in this call. Test the actual core lengths separately.
    visits, limits = a.widths(q, [(i, w, x+(1,), ()) for i, w, x, y in rules])
    assert min(len(rules[n][2])-k for n, k, _, _ in limits) == 4
    tests = defaultdict(list)
    for n, (src, trigger, core, post) in enumerate(rules):
        path = core_path(c, specs[n])
        assert all(q.follow(i, trigger) == path[0] for i in src)
        assert 8 < len(core) <= 18
        for k, digit in enumerate(core[:8]):
            for t in q.ends(path[k]):
                if q.adj[t][digit-1] < 0:
                    continue
                assert c.active[t] & (1 << digit)
                if k >= 3 and not any((n,k,t,h) in limits for h in range(a.N)):
                    continue
                p = len(core)-k
                assert 4 <= p <= 18
                if p == 4:
                    assert k == 5 and (n,t) in ((5,24),(7,29))
                tests[p,t].append((n, k, q.interval(t, core[k:]+post)))
    alarms = []
    checks = Counter()
    for file in ('bres', 'lowres'):
        with (root/file).open('rb') as f:
            for line in f:
                if file == 'lowres' and not line.startswith(b'4 '):
                    continue
                p, idx, *band = map(int, line.split())
                g, b = divmod(idx, a.W)
                i, j = divmod(g//2, a.N)
                r = q.ratio[b:b+2]
                for side, (t, other) in enumerate(((i,j), (j,i))):
                    for n, k, tail in tests.get((p,t), ()):
                        if k >= 3:
                            u = limits.get((n,k,t,other), 0)
                            if (u*a.Q < r[0]*a.U if side else u*r[1] < a.Q*a.U):
                                continue
                        opp = q.partner(other, 0 if side else g%2)
                        for l, h in zip(band[::2], band[1::2]):
                            for z in range(l,h):
                                checks[p] += 1
                                if a.feasible(r, side, g%2, tail, opp, z):
                                    alarms.append((idx,z,side,k,n))
    counts = Counter((n,k) for _,_,_,k,n in alarms)
    alarms.extend((i,z,0,0,-1) for i,z in DELETE)
    assert len(set(alarms)) == len(alarms) and not any(x[0] == 62405 for x in alarms)
    with dest.open('w', encoding='ascii') as out:
        print(*c.active, file=out)
        print(len(specs), file=out)
        for src, trigger, text, end in specs:
            print(len(src), *src, trigger or '-', text, end or '-', file=out)
        print(len(alarms), file=out)
        for row in sorted(alarms):
            print(*row, file=out)
    return dict(paths=visits, width_combinations=len(limits), unit=a.U,
                height_tests=sum(checks.values()), tests_at_four=checks[4],
                counts=[sum(h for (i,k),h in counts.items() if i == n)
                        for n in range(len(rules))],
                marks_at_four=[counts[5,5],counts[7,5]], deleted=len(DELETE),
                flags=len(alarms), sha256=d.plan.filehash(dest))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    import json
    print(json.dumps(make_plan(Path(sys.argv[1]), Path(sys.argv[2])), indent=2))
