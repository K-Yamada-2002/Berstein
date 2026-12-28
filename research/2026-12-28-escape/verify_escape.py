"""Replay. Pass --cached-ranks DIR only for the previously verified rank files."""
import argparse
from fractions import Fraction as F
import json
import os
from pathlib import Path
from shutil import copyfile
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory

import plan
from arrival import pitch
from guard import guard, in_sqrt10

HERE = plan.HERE
LOW, HIGH = F('4.31179682'), F('4.312')


def prepare(root, cached_ranks, *, low=LOW, rules=plan.RULES, deleted=plan.DELETE, value=in_sqrt10):
    branch = plan.OLD / 'branch'
    proof = json.loads((branch / 'verification.json').read_text())
    old = plan.OLD / 'independent-2026-12-25/four-recomputed.json'
    independent = json.loads(old.read_text())
    assert independent['early'] == plan.PINS['lowres']
    assert proof['sha256'] == independent['source'] == plan.PINS['bres']
    if cached_ranks is None:
        assert pitch.replay.replay(root, early=True) == proof
    else:
        for f in ('bres', 'lowres'):
            copyfile(cached_ranks / f, root / f)

    cfg, _, bind, _, _ = pitch.replay.base.data(root)
    assert cfg['roots'][0] == ['111111', '1231']
    assert bind.side('111111')[0] == 1 and bind.side('1231')[0] == 32
    entry = bind.chain(cfg['roots'][:1], low, HIGH)
    assert entry == proof['entry'] == independent['entry'] and entry[0]['cell'] == 62405
    flags = plan.make_plan(root, root / 'alarms', rules, deleted)
    cap = guard(rules, value)
    assert low < F(cap['lower']) <= F(cap['upper']) < HIGH
    return dict(inputs=plan.PINS, entry=entry, entry_test=[str(low), str(HIGH)],
                plan=flags, guard=cap)


def report(inputs, strategy):
    assert strategy['flags'] == inputs['plan']['flags'] and not strategy['unresolved']
    left = strategy['cells']
    for p in strategy['passes']:
        left -= len(p['verified'])
        assert p['remaining'] == left
    assert left == 0
    return plan.four.compact(dict(**inputs, strategy=strategy))


def verify(root, cached_ranks, **options):
    inputs = prepare(root, cached_ranks, **options)
    binary = root / 'escape'
    check_call([os.environ.get('CXX', 'c++'), '-std=c++17', '-O3',
                HERE / 'check.cpp', '-o', binary])
    with (root / 'alarms').open('rb') as f:
        out = check_output([binary, *(root / n for n in plan.PINS)], stdin=f)
    return report(inputs, json.loads(out))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cached-ranks', type=Path)
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        print(json.dumps(verify(Path(tmp), args.cached_ranks), indent=2))
