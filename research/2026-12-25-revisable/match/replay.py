"""Matched-length game on the frozen 42-state Hazel width table. Python 3.10+."""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import sys

HERE = Path(__file__).resolve().parent
WIDTH = HERE.parents[1] / '2026-12-20-width'
PREVIOUS = HERE.parents[1] / '2026-12-23-guard'
sys.path[:0] = [str(WIDTH), str(PREVIOUS)]
import departure as base
import reach
import windows
import audit

LOW = F('4.3118997824499373')
CAP = F('4.311899782449937295')
HIGH = F('4.312')


def initial(chart, path, layers):
    # Use the same rational bounds on first landing as the earlier strategy.
    _, starts, cuts = reach.geometry(chart)
    assert max(z for (t, b, z), hi in starts.items() if hi >= cuts[0]) <= 7
    old = defaultdict(list)
    missing = defaultdict(int)
    for line in path.read_text().splitlines():
        p, row, *bands = map(int, line.split())
        assert 5 <= p < 12 and 0 <= row < 42**2*838 and len(bands)%2 == 0
        old[p+1].append(row)
        missing[p] += sum(h-l for l, h in zip(bands[::2], bands[1::2]))
    assert len(layers) == 12
    trace = []
    for j, layer in enumerate(layers, 1):
        assert layer['digits'] == min(8, j+3) and layer['layer'] == j
        if j >= 5:
            assert len(old[j+1]) == layer['incomplete'] and missing[j] == layer['missing']
        mx = 7 if j <= 10 else 0
        if j >= 11:
            # Rank j has not yet been admitted after round j-1.
            for row in old[j]:
                group, k = divmod(row, 419)
                i, b = divmod(group//2, 42)
                for u, v, r in ((i, b, 1/cuts[k+1]), (b, i, cuts[k])):
                    for z in range(2, 8):
                        if starts[u, v, z] >= r:
                            mx = max(mx, z)
        assert mx+j-1 <= 16
        trace.append([j, mx, mx+j-1])
    assert [a[1] for a in trace[-2:]] == [6, 5]
    return trace


def certify(tmp, report, stats, residual):
    cfg, chartobj, bind, chart, _ = base.data(tmp)
    assert cfg == windows.cfg
    assert report == json.loads((WIDTH/'verification.json').read_text())['hazel']
    assert report['closure']['failures'] == 0 and CAP < LOW < HIGH
    assert stats == json.loads((HERE/'layers.json').read_text())
    assert stats['active'] == base.cycle(chartobj, cfg['period'])
    assert stats['active'] == {str(s): int(w[0]) for s,w in reach.TAIL.items()}
    assert stats['layers'][-1]['missing'] == stats['layers'][-1]['incomplete'] == 0
    entry = bind.chain([['111111', '1231']], LOW, HIGH)
    assert entry == report['entries'][:1] and cfg['roots'][0] == ['111111', '1231']
    assert bind.side('1231')[0] == 32 and reach.TAIL[32] == '3231' and 3+11 < 17
    trace = initial(chart, residual, stats['layers'])
    guard = windows.check(17, CAP)
    assert F(guard['largest_bound']) <= CAP
    assert audit.BANS == cfg['bans']
    audit.BLOCK = guard['block']
    audit.LIMIT, audit.DEN = CAP.numerator, CAP.denominator
    visits = [audit.visit(35, '', '')] + [
        sum(audit.visit(k, a, b) for k in range(1, 35))
        for a,b in [('111111','1231'), ('1231','111111')]]
    prefixes = {w[:j] for w in chartobj.bans for j in range(len(w)) if windows.legal(w[:j])}
    pads = {w: next(z for z in ['', *'123'] + [a+b for a in '123' for b in '123']
                    if windows.legal(w+z+'2'*9)) for w in sorted(prefixes)}
    assert max(map(len, chartobj.bans)) == 9
    assert all(windows.legal(x+a+'2'*9+b[::-1]+y[::-1])
               for x,a in pads.items() for y,b in pads.items())
    assert len(pads) == 37
    return dict(source=report['closure'], entry=entry, trace=trace,
                sha256=sha256(residual.read_bytes()).hexdigest(), guard=guard,
                independent_visits=visits, joins=len(pads)**2, low=str(LOW), high=str(HIGH))


def replay():
    with TemporaryDirectory() as d:
        p = Path(d)
        original = json.loads(base.run(*base.PY, WIDTH/'verify.py', 'hazel'))['hazel']
        *_, chart, rows = base.data(p)
        binary, residual = p/'escape', p/'miss'
        base.run(os.environ.get('CXX','c++'), '-std=c++17', '-O3', HERE/'escape.cpp', '-o', binary)
        stats = json.loads(base.run(binary,chart,rows,24,4,residual))
        return certify(p,original,stats,residual)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    print(json.dumps(replay(), indent=2))
