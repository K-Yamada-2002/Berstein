"""Replay the active-edge calculation, including the older closure proof."""
from hashlib import sha256
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import sys

HERE = Path(__file__).resolve().parent
WIDTH = HERE.parents[1] / '2026-12-20-width'
sys.path.insert(0, str(WIDTH))
import departure as base
import active

LOW = Fraction("4.311899766276825")
UP = Fraction("4.312")


def check(root, report, stats):
    original = json.loads((WIDTH / 'verification.json').read_text())['hazel']
    assert report == original and report['closure']['failures'] == 0
    cfg, chart, bind, path, rows = base.data(root)
    assert stats == json.loads((HERE / 'layers.json').read_text())
    assert cfg['roots'][0] == ['111111', '1231']
    assert bind.side('111111')[0] == 1 and bind.side('1231')[0] == 32
    entry = bind.chain(cfg['roots'][:1], LOW, UP)
    assert entry == report['entries'][:1]
    residual = root / 'bres'
    result = active.verify(path, residual, stats, LOW)
    return dict(source=report['closure'], entry=entry,
                sha256=sha256(residual.read_bytes()).hexdigest(), **result,
                lower=str(LOW), upper=str(UP))


def replay(root, early=False):
    *_, path, rows = base.data(root)
    binary = root / 'branch'
    base.run(os.environ.get('CXX', 'c++'), '-std=c++17', '-O3',
             HERE / 'branch.cpp', '-o', binary)
    args = [root / 'lowres'] if early else []
    stats = base.run(binary, path, rows, 22, 4, root / 'bres', *args)
    (root / 'out.json').write_text(stats)
    report = base.run(*base.PY, WIDTH / 'verify.py', 'hazel')
    (root / 'old.json').write_text(report)
    return check(root, json.loads(report)['hazel'], json.loads(stats))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    with TemporaryDirectory() as folder:
        print(json.dumps(replay(Path(folder)), indent=2))
