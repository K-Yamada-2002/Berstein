"""Small audit of the guards, overlap, rounding and receipt arithmetic.

This does not replay the rank files or the C++ covering computation.
"""
from fractions import Fraction as F
from math import isqrt
import json

from guard import guard
from literal import audit
from plan import HERE, OLD, PINS, DELETE, RULES


def endpoints(a, b, d):
    # Enclose (a - b sqrt(10))/d with strict rational bounds.
    unit = 10**90
    root = isqrt(10*unit*unit)
    assert b > 0 and d > 0 and root**2 < 10*unit*unit < (root+1)**2
    return F(a*unit-b*(root+1), d*unit), F(a*unit-b*root, d*unit)


def check_landings(plan, name):
    other = json.loads((HERE / name).read_text())
    assert other['plan_sha256'] == plan['sha256']
    assert other['marks'] == plan['flags']
    assert other['required'] == sum(other['counts'])
    assert len(other['counts']) == len(plan['counts'])
    assert all(a <= b for a, b in zip(other['counts'], plan['counts']))


def check():
    rec = json.loads((HERE / 'verification.json').read_text())
    literal = json.loads((HERE / 'literal.json').read_text())
    cap = guard()
    assert cap == rec['guard'] and json.loads(json.dumps(audit())) == literal
    a, b, d = 1590574013425, 12288665, 368879893278
    assert cap['exact'] == [str(F(a, d)), str(F(-b, d))]
    l, h = endpoints(a, b, d)
    r = F('4.311796826658474685')
    lit = literal['bound']
    assert F(cap['lower']) < l < h < F(cap['upper']) < r
    assert h < F(lit['arm_upper'], lit['denominator']) < r
    assert F(lit['fixed_upper'], lit['denominator']) < l
    old_lo, old_hi = endpoints(8311159988035657, 339714260, 1927537420105401)
    assert r < old_lo and F('0.000004763844693633') < old_lo-h
    assert old_hi-l < F('0.000004763844693635')

    width = HERE.parent / '2026-12-20-width'
    base = json.loads((width / 'verification.json').read_text())['hazel']
    span = json.loads((width / 'hazel-span.json').read_text())
    rank = json.loads((OLD / 'branch/verification.json').read_text())
    assert rank['entry'] == rec['entry'] == base['entries'][:1]
    assert rec['inputs'] == PINS and rank['sha256'] == PINS['bres']
    assert PINS['chart'] == base['chart_sha256']
    assert PINS['rows'] == base['rows_sha256'] == span['rows_sha256']
    assert rank['source'] == base['closure'] == span['closure']
    assert base['closure']['failures'] == 0
    l0, h0 = map(F, rec['entry'][0]['guaranteed'])
    lo, hi = map(F, rec['entry_test'])
    assert l0 < lo < l and r < F(base['lower']) < hi == F('4.312') < h0
    assert base['upper'] == span['initial_upper'] and hi < F(base['upper'])
    assert F(span['continuation']['last_bound']) > F('4.52005')
    assert F(span['continuation']['min_overlap_and_advance']) > 0
    marks, proof = rec['plan'], rec['strategy']
    check_landings(marks, 'landings.json')
    assert len(marks['counts']) == len(RULES) and marks['deleted'] == len(DELETE)
    assert sum(marks['counts']) + len(DELETE) == marks['flags'] == proof['flags']
    prior, remaining = 0, proof['cells']
    for phase in proof['passes']:
        assert phase['retained'] == prior and phase['success'] <= phase['tested']
        prior += phase['success']
        remaining -= phase.get('verified_count', len(phase.get('verified', [])))
        assert phase['remaining'] == remaining
    assert remaining == proof['unresolved'] == 0
    print('Guards and endpoint arithmetic agree. The receipt is consistent.')
    print('Run verify_escape.py for the covering proof.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    check()
