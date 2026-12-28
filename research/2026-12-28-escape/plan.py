"""Generate the complete set of first landings from the verified rank data.

The old four obligations precede the two with a preceding 2.  An alarm
records only an active core length. The checker reads the full strings.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / '2026-12-25-revisable'
sys.path.insert(0, str(OLD / 'local'))
import four
from active import Controller, N, W, Q
from forbidden import compatible, residuals

# (ordinary incoming states, activating digit if any, active core, final digits)
RULES = (
    ((17,), '', '11213112313', ''),
    ((17,), '', '11312112313', ''),
    ((32,), '', '32113121123', ''),
    ((32,), '', '321121311231', ''),
    ((8, 27), '2', '1121311231', '213'),
    ((8,), '2', '1131211231', '21'),
)
DELETE = tuple(four.EXTRA) + (
    (1348788, 154), (1345855, 154), (1345436, 154),
    (1351308, 155), (1352145, 154), (1352145, 155), (1366944, 160), (310977, 104),
)
PINS = dict(chart='8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd',
            rows='97828b0f11b1209d6d0a7ffa5136442d3b136cfb56a0014da17242367651b3f0',
            bres='3f81a05b2bf7be8916d799b8fe843f592fa6e390abbf4ddd9cee9388e85a9935',
            lowres='7f633d103575bce716f580c66daa387e47aba6cc73cea824787d24f62d13c858')


def filehash(path):
    h = sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def chart(folder):
    assert all(filehash(folder / f) == value for f, value in PINS.items())
    layers = json.loads((OLD / 'branch/layers.json').read_text())
    measured = json.loads((OLD / 'independent-2026-12-25/rank-reports.json').read_text())
    assert len(measured) == len(layers["layers"]) == 19
    for old, stage in zip(measured, layers["layers"]):
        assert old == dict(layers, layers=[stage])
    c = Controller(folder / 'chart', layers)
    assert c.active[16] == 0
    # The actual ordinary shape is still known at an optional menu.
    for i, w in ((1, '111111'), (32, '1231')):
        x = F(0)
        for d in map(int, w):
            x = 1/(d+x)
        assert c.states[i][3] < x*Q < c.states[i][4]
    for row in c.states[:34]:
        l, h = row[3:5]
        for d, j in enumerate(row[:3], 1):
            if j >= 0:
                a, b = c.states[j][3:5]
                assert a*(d*Q+h) <= Q*Q <= b*(d*Q+l)
    return c


def core(c, spec):
    sources, activation, text, final = spec
    assert sources and set(sources) <= set(range(34))
    if activation:
        assert activation == '2'
        assert all(c.adj[i][1] == 17 for i in sources)
        start = 17
    else:
        start, = sources
    q = [start]
    for d in map(int, text):
        assert c.active[q[-1]] & (1 << d)
        q.append(c.adj[q[-1]][d - 1])
        assert 0 <= q[-1] < 34
    # The same core alarm can impose several simultaneous obligations.
    ends = final.split(',')
    assert len(ends) == 1 or (activation and all(ends))
    for post in ends:
        i = q[-1]
        for d in map(int, post):
            assert 1 <= d <= 3
            for t in (i, c.part[i]):
                if t >= 0:
                    assert not (c.active[t] & (1 << d))
            i = c.adj[i][d - 1]
            assert i >= 0
    return q


def landings(c, bins, limits, spec):
    # Derived from reroute/forbidden.py. The active part alone suffices
    # for an outer test. Prove that the shorter words never need rank 4.
    _, _, text, _ = spec
    path = core(c, spec)
    word = tuple(map(int, text))
    for s in range(7):
        p = len(word) - s
        for t in (path[s], c.part[path[s]]):
            if t < 0 or c.adj[t][word[s]-1] < 0:
                continue
            assert c.active[t] & (1 << word[s])
            x, y = c.coordinate(t, word[s:], path[-1])
            for other in range(N):
                if s:
                    limit = limits[t, other].get((path[0], word[:s]), 0)
                    if not limit:
                        continue
                assert 5 <= p <= 18
                for side, (i, j) in enumerate(((t, other), (other, t))):
                    for flip in (0, 1):
                        g = (i*N+j)*2 + flip
                        for k, band in bins[p, g]:
                            if s and limit < (F(c.cuts[k], Q) if side else F(Q, c.cuts[k+1])):
                                continue
                            for a, b in zip(band[::2], band[1::2]):
                                for z in range(a, b):
                                    if compatible(c, k, side, flip, x, y, other, z):
                                        yield g*W+k, z, side, s


def make_plan(folder, dest, rules=RULES, deleted=DELETE):
    c = chart(folder)
    limits = c.width_bounds()
    assert all(1 <= len(w) <= 6 for m in limits.values() for _, w in m)
    bounds = [limits[t, b][i, w] for i in range(34) for n in (1, 2)
              for w, end in c.words(i, n, True)
              for t in (end, c.part[end]) if t >= 0 and c.active[t]
              for b in range(N)]
    assert min(bounds) >= F(Q, c.cuts[0])
    bins = residuals(folder / 'bres', 5)
    alarms, counts = [], []
    cases = {}
    for j, spec in enumerate(rules):
        key = (core(c, spec)[0], spec[2])
        if key not in cases:
            cases[key] = list(landings(c, bins, limits, spec))
        counts.append(len(cases[key]))
        alarms.extend((*v, j) for v in cases[key])
    alarms.extend((i, z, 0, 0, -1) for i, z in deleted)
    assert all(v[0] != 62405 for v in alarms)
    assert len(alarms) == len(set(alarms))
    with dest.open('w', encoding='ascii') as f:
        print(*c.active, file=f)
        print(len(rules), file=f)
        for src, start, text, post in rules:
            print(len(src), *src, start or '-', text, post or '-', file=f)
        print(len(alarms), file=f)
        for a in sorted(alarms):
            print(*a, file=f)
    return dict(counts=counts, deleted=len(deleted), flags=len(alarms),
                limit_count=sum(map(len, limits.values())),
                extension_checks=len(bounds), min_ratio_bound=str(min(bounds)),
                max_ratio=str(F(Q, c.cuts[0])), sha256=filehash(dest))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('assertions must be enabled')
    print(json.dumps(make_plan(Path(sys.argv[1]), Path(sys.argv[2])), indent=2))
