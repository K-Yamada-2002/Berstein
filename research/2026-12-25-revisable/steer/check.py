"""Recompute flags from the chart, then verify all substitutions and protections."""
from fractions import Fraction as F
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BRANCH = HERE.parent / 'branch'
sys.path[:0] = [str(BRANCH), str(HERE.parent / 'reroute')]
import replay
from active import A, Controller, extrema
from forbidden import landings, residuals


WORDS = (
    (30, "13211312112313"),
    (32, "32112131123132"),
    (17, "112131123132313"),
    (32, "3231321131211231"),
)
EXTRA = [(976623, 206)]
LOWER, UPPER = F("4.311892650406071"), F("4.312")


def plan(c, path, stats):
    limits = c.width_bounds()
    assert all(1 <= len(w) <= 6 for m in limits.values() for _, w in m)
    first = min(len(w) for _, w in WORDS)-6
    assert 5 <= first <= 18
    bins = residuals(path, first)
    flags = []
    sizes = []
    for origin, text in WORDS:
        before = len(flags)
        for idx, z, side, s, rest in landings(c, bins, limits, origin, text):
            assert text[s:] == rest and len(rest) >= first
            flags.append((idx, z, side, s, origin, text))
        sizes.append(len(flags)-before)
    assert len(set(flags)) == len(flags)
    flags = sorted(flags)+[(idx, z, 0, 0, 0, '-') for idx, z in EXTRA]
    assert all(idx != 62405 for idx, *_ in flags)
    text = ''.join(' '.join(map(str, f))+'\n' for f in flags)

    old, _, _ = c.landing(path, stats, limits)
    nodes, edges = c.machine(old)
    banned = {(i, tuple(map(int, w))) for i, w in WORDS}
    dead = {k for k, (_, w, h) in enumerate(nodes)
            if any((h[t], w[t:]) in banned for t in range(len(w)))}
    assert all(k >= 34 for k in dead)
    keep = [(i, d, j) for i, d, j in edges if i not in dead and j not in dead]
    assert max(map(len, c.pads())) < first
    result = extrema(nodes, keep, 76)
    assert F(max(result['arm'], result['fixed']), A)+F(2, 2**79) < LOWER
    s = ''.join(f'{i} {d} {j}\n' for i, d, j in keep).encode()
    return text, dict(landings=sizes, extra=EXTRA, blocked=len(dead),
                      edges=len(keep), graph_sha256=sha256(s).hexdigest(),
                      rounds=76, denominator=A, bounds=result)


def check(root, proof):
    assert proof == json.loads((BRANCH / 'verification.json').read_text())
    early, path = root / 'lowres', root / 'bres'
    assert sha256(path.read_bytes()).hexdigest() == proof['sha256']
    cfg, _, bind, graph, rows = replay.base.data(root)
    entry = bind.chain(cfg['roots'][:1], LOWER, UPPER)
    assert entry == proof['entry']
    assert entry[0]['cell'] == 62405
    stats = json.loads((BRANCH / 'layers.json').read_text())
    c = Controller(graph, stats)
    text, details = plan(c, path, stats)
    binary = root / 'steer'
    replay.base.run(os.environ.get('CXX', 'c++'), '-std=c++17', '-O3',
                    HERE / 'steer.cpp', '-o', binary)
    data = ' '.join(map(str, c.active))+'\n'+text
    route = json.loads(subprocess.check_output(
        [str(x) for x in (binary, graph, rows, path, early)], input=data, text=True))
    assert route['flags'] == sum(details['landings'])+len(EXTRA)
    return dict(source=proof['sha256'], early=sha256(early.read_bytes()).hexdigest(),
                entry=entry, strategy=route, flags_sha256=sha256(text.encode()).hexdigest(),
                **details, lower=str(LOWER), upper=str(UPPER))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    with TemporaryDirectory() as directory:
        root = Path(directory)
        proof = replay.replay(root, early=True)
        print(json.dumps(check(root, proof), indent=2))
