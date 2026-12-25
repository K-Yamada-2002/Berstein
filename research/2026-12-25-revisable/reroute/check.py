"""Full end-to-end replay. Python assertions must be enabled."""
from fractions import Fraction
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BRANCH = HERE.parent / 'branch'
sys.path.insert(0, str(BRANCH))
import replay
import forbidden

LOWER = Fraction("4.311899558965672")
UPPER = Fraction("4.312")


def check(root, proof):
    assert proof == json.loads((BRANCH / 'verification.json').read_text())
    residual = root / 'bres'
    assert sha256(residual.read_bytes()).hexdigest() == proof['sha256']
    cfg, _, bind, graph, rows = replay.base.data(root)
    entry = bind.chain(cfg['roots'][:1], LOWER, UPPER)
    assert entry == proof['entry']
    stats = json.loads((BRANCH / 'layers.json').read_text())
    c = replay.active.Controller(graph, stats)
    text = (HERE / 'flags.txt').read_text()
    flags = {}
    for line in text.splitlines():
        idx, z, h, n = map(int, line.split())
        assert (idx, z, h) not in flags
        flags[idx, z, h] = n
    binary = root / 'route'
    replay.base.run(os.environ.get('CXX', 'c++'), '-std=c++17', '-O3',
                    HERE / 'route.cpp', '-o', binary)
    data = ' '.join(map(str, c.active))+'\n'+text
    route = json.loads(subprocess.check_output(
        [str(x) for x in (binary, graph, rows, residual)], input=data, text=True))
    assert route['flags'] == len(flags)
    screen = forbidden.screen(c, residual, stats, flags, LOWER)
    return dict(source=proof['sha256'], entry=entry, reroute=route,
                flags_sha256=sha256(text.encode()).hexdigest(),
                **screen, lower=str(LOWER), upper=str(UPPER))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    with TemporaryDirectory() as folder:
        root = Path(folder)
        print(json.dumps(check(root, replay.replay(root)), indent=2))
