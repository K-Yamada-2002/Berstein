"""Replay the shorter final strings. With --audit, check just the records and guards."""
import argparse
from fractions import Fraction as F
import json
from math import isqrt
from pathlib import Path
from tempfile import TemporaryDirectory

import audit
import guard
import literal
import plan
import verify_escape

RULES = plan.RULES[:4] + (
    ((8, 27), '2', '1121311231', '21'),
    ((8,), '2', '1131211231', '2'),
)
DELETE = plan.DELETE + ((301301, 91), (641025, 55), (711416, 55),
                        (1364275, 153), (1415038, 115))
DIGITS = ('2132112131123121',) + tuple(
    x + '211312112312' for x in ('111213', '21213', '31213'))
LOW, BOUND = F('4.31178401'), F('4.311784014239660212')


def quadratic(path):
    """Return u, v, m with value u+v*sqrt(m), m in {10,165}."""
    a, b, c, d = guard.q.matrix(path[1])
    disc = (d-a)**2 + 4*b*c
    assert b*c > 0 and disc > 0
    for m in (10, 165):
        k = isqrt(disc // m)
        if m*k*k == disc:
            break
    else:
        raise ValueError('unexpected period')
    u, v = F(a-d, 2*c), F(k, 2*c)
    a, b, c, d = guard.q.matrix(path[0])
    x, y = c*u+d, c*v
    h = x*x-m*y*y
    return ((a*u+b)*x-m*a*v*y)/h, (a*v*x-(a*u+b)*y)/h, m


def value(left, right):
    coefficients = {1: F(3), 10: F(0), 165: F(0)}
    for path in (left, right):
        u, v, m = quadratic(path)
        coefficients[1] += u
        coefficients[m] += v
    return tuple(coefficients.values())


OPTIONS = dict(low=LOW, rules=RULES, deleted=DELETE, value=value)


def guards():
    cap = guard.guard(RULES, value)
    words = literal.audit(DIGITS, RULES)
    a, b, c = map(F, cap['exact'])
    assert (a, b, c) == (F(34746025189, 8046243114), -F(2, 12228333), -F(1, 1974))
    u = 10**90
    x, y = isqrt(10*u*u), isqrt(165*u*u)
    lo = a+b*F(x+1, u)+c*F(y+1, u)
    hi = a+b*F(x, u)+c*F(y, u)
    assert LOW < F(cap['lower']) < lo < hi < F(cap['upper']) < BOUND
    assert BOUND - F(1, 10**18) < lo
    d = words['bound']
    assert F(d['fixed_upper'], d['denominator']) < lo
    assert hi < F(d['arm_upper'], d['denominator']) < BOUND
    return cap, words


def check():
    audit.check()
    original = json.loads((plan.HERE / 'verification.json').read_text())
    rec = json.loads((plan.HERE / 'short.json').read_text())
    cap, words = guards()
    proof = rec['proof']
    assert json.loads(json.dumps(words)) == rec['literal'] and proof['guard'] == cap
    assert proof['entry'] == original['entry'] and proof['inputs'] == plan.PINS
    l, h = map(F, proof['entry'][0]['guaranteed'])
    assert l < LOW < BOUND < F(original['guard']['lower']) < verify_escape.HIGH < h
    assert proof['entry_test'] == [str(LOW), str(verify_escape.HIGH)]
    marks, strategy = proof['plan'], proof['strategy']
    audit.check_landings(marks, 'short-landings.json')
    assert marks['counts'] == original['plan']['counts'] and marks['deleted'] == len(DELETE)
    assert marks['flags'] == sum(marks['counts']) + len(DELETE) == strategy['flags']
    prior, left = 0, strategy['cells']
    for phase in strategy['passes']:
        assert phase['retained'] == prior and phase['success'] <= phase['tested']
        prior += phase['success']
        left -= phase.get('verified_count', len(phase.get('verified', [])))
        assert phase['remaining'] == left
    assert strategy['unresolved'] == left == 0
    print('Shorter guards and receipt agree. Use short.py without --audit for the cover.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--audit', action='store_true')
    mode.add_argument('--cached-ranks', type=Path)
    args = parser.parse_args()
    if args.audit:
        check()
    else:
        with TemporaryDirectory() as tmp:
            result = verify_escape.verify(Path(tmp), args.cached_ranks, **OPTIONS)
            cap, words = guards()
            assert cap == result['guard']
            print(json.dumps(dict(proof=result, literal=words), indent=2))
