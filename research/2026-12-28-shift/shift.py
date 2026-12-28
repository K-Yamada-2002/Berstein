"""Rebuild a Hazel guard strengthened only after a specified past."""
import argparse
from collections import Counter
from fractions import Fraction as F
import json
import os
from pathlib import Path
from subprocess import check_call, check_output
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / '2026-12-28-escape'
sys.path.insert(0, str(BASE))
import audit
import audit_landings
import guard
import literal
import plan
import three
import verify_escape as old

MASK = HERE / 'histories.txt'
RECEIPT = HERE / 'verification.json'
LOW, BOUND = F('4.31177457'), F('4.311774579307609338')
CORE = '1131211231'
STRENGTHENED = three.RULES + (((6,), '132', CORE, ''),)
LITERALS = three.DIGITS + ('312132' + CORE,)
A, B, D = 123261386429526, 113917660, 28587075674547


def histories():
    head, *lines = MASK.read_text(encoding='ascii').splitlines()
    assert head == '6 13'
    assert three.RULES[5] == ((8,), '2', CORE, '2,113,1121')
    assert STRENGTHENED[6] == ((6,), '13' + three.RULES[5][1], CORE, '')
    cells = [tuple(map(int, line.split())) for line in lines]
    assert cells == sorted(set(cells)) and len(cells) == 70
    counts = Counter()
    for row, z, side, n in cells:
        assert 0 <= row < 42*42*2*419 and row != 62405 and 0 <= z < 208
        assert side in (0, 1) and n in (1, 2)
        counts[str(n)] += 1
    return dict(sha256=plan.filehash(MASK), start=6, path='13',
                lengths=dict(sorted(counts.items())))


def bounds():
    cap = guard.guard(STRENGTHENED)
    word = literal.audit(LITERALS, STRENGTHENED)
    lo, hi = audit.endpoints(A, B, D)
    assert cap['exact'] == [str(F(A, D)), str(F(-B, D))]
    assert cap['left'] == ['11231212131133', '1323']
    assert cap['right'] == ['121123111223', '1323']
    assert LOW < BOUND-F(1, 10**18) < F(cap['lower']) < lo < hi < F(cap['upper']) < BOUND
    assert max(map(len, cap['pads'])) <= 4
    h = word['bound']
    assert F(h['fixed_upper'], h['denominator']) < lo
    assert hi < F(h['arm_upper'], h['denominator']) < BOUND
    a, b = audit.endpoints(680535353552, 652908, 157831094031)
    assert F('0.00000753849201897383045') < a-hi < b-lo < F('0.00000753849201897383046')
    return cap, json.loads(json.dumps(word))


def landing_audit(root):
    # Keep the six core signatures and all the original marks, but
    # check the entire sixth core cylinder, dropping all its post digits.
    original = root / 'alarms'
    lines = original.read_bytes().splitlines(keepends=True)
    assert lines[7] == b'1 8 2 1131211231 2,113,1121\n'
    lines[7] = b'1 8 2 1131211231 -\n'
    path = root / 'no-post'
    path.write_bytes(b''.join(lines))
    return audit_landings.audit(root, path)


def receipt(inputs, inverse_tests, landing_tests, strategy):
    inputs = dict(inputs)
    inputs['guard'], words = bounds()
    assert strategy['histories'] == 70
    return dict(proof=old.report(inputs, strategy), literal=words,
                histories=histories(), forward=inverse_tests, landings=landing_tests)


def check(result):
    reference = json.loads((BASE / 'three.json').read_text())['proof']
    proof = result['proof']
    assert proof['inputs'] == reference['inputs'] == plan.PINS
    assert proof['entry'] == reference['entry']
    assert proof['entry_test'] == [str(LOW), str(old.HIGH)]
    start, stop = map(F, proof['entry'][0]['guaranteed'])
    assert start < LOW < BOUND < old.HIGH < stop
    cap, words = bounds()
    assert cap == proof['guard'] and words == result['literal']
    assert histories() == result['histories']
    assert result['forward'] == dict(states=47, contexts=81, hands=995034, tests=13930476)
    marks = proof['plan']
    assert marks == reference['plan']
    alt = result['landings']
    assert len(alt['counts']) == len(marks['counts']) == 6
    assert all(a <= b for a, b in zip(alt['counts'], marks['counts']))
    assert alt['required'] == sum(alt['counts'])
    strategy = proof['strategy']
    assert strategy['flags'] == marks['flags'] == alt['marks'] == 392538
    assert strategy['histories'] == 70
    left, saved = strategy['cells'], 0
    assert 0 < left <= strategy['refused'] + strategy['histories']
    for phase in strategy['passes']:
        assert phase['retained'] == saved and phase['success'] <= phase['tested']
        saved += phase['success']
        left -= phase.get('verified_count', len(phase.get('verified', [])))
        assert left == phase['remaining']
    assert strategy['unresolved'] == left == 0


def run(root, cache):
    inputs = old.prepare(root, cache, low=LOW, rules=three.RULES, deleted=three.DELETE)
    results = []
    for name in ('history_audit', 'check'):
        binary = root / name
        check_call([os.environ.get('CXX', 'c++'), '-std=c++17', '-O3',
                    HERE / (name + '.cpp'), '-o', binary])
        with (root / 'alarms').open('rb') as source:
            results.append(json.loads(check_output(
                [binary, *(root / f for f in plan.PINS), MASK], stdin=source)))
    out = receipt(inputs, results[0], landing_audit(root), results[1])
    check(out)
    return out


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--audit', action='store_true', help='check the bounds and receipt only')
    mode.add_argument('--cached-ranks', type=Path)
    args = parser.parse_args()
    if args.audit:
        check(json.loads(RECEIPT.read_text()))
        print('Heights, overlap and receipt agree. The cover was not rerun.')
    else:
        with TemporaryDirectory() as tmp:
            print(json.dumps(run(Path(tmp), args.cached_ranks), indent=2))
