"""Three possible endings of a shared alarm. Rebuild the plan and check the guard."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import audit
import guard
import literal
import plan
import short
import verify_escape

RULES = short.RULES[:4] + (
    ((8, 11, 27), '2', '1121311231', '21'),
    ((8,), '2', '1131211231', '2,113,1121'),
)
DELETE = short.DELETE + ((1346686, 154), (1352144, 154))
DIGITS = ('2132112131123121', '11132112131123121') + tuple(
    u+'21131211231'+z for u in ('111213','21213','31213') for z in ('2','113','1121'))
LOW, BOUND = F('4.31178211'), F('4.311782117799628312')
OPTIONS = dict(low=LOW, rules=RULES, deleted=DELETE)


def guards():
    cap = guard.guard(RULES)
    words = literal.audit(DIGITS, RULES)
    a, b, d = 680535353552, 652908, 157831094031
    assert cap['exact'] == [str(F(a, d)), str(F(-b, d))]
    lo, hi = audit.endpoints(a, b, d)
    assert LOW < F(cap['lower']) < lo < hi < F(cap['upper']) < BOUND
    assert BOUND - F(1, 10**18) < lo
    h = words['bound']
    assert F(h['fixed_upper'], h['denominator']) < lo
    assert hi < F(h['arm_upper'], h['denominator']) < BOUND
    return cap, words


def check():
    short.check()
    cap, words = guards()
    rec = json.loads((plan.HERE / 'three.json').read_text())
    proof = rec['proof']
    assert json.loads(json.dumps(words)) == rec['literal']
    assert proof['guard'] == cap and proof['inputs'] == plan.PINS
    prior = json.loads((plan.HERE / 'short.json').read_text())['proof']
    assert proof['entry'] == prior['entry']
    l, h = map(F, proof['entry'][0]['guaranteed'])
    assert l < LOW < BOUND < F(prior['guard']['lower']) < verify_escape.HIGH < h
    assert proof['entry_test'] == [str(LOW), str(verify_escape.HIGH)]
    marks, strategy = proof['plan'], proof['strategy']
    audit.check_landings(marks, 'three-landings.json')
    assert marks['counts'] == prior['plan']['counts'] and marks['deleted'] == len(DELETE)
    assert marks['flags'] == sum(marks['counts']) + len(DELETE) == strategy['flags']
    retained, left = 0, strategy['cells']
    for phase in strategy['passes']:
        assert phase['retained'] == retained and phase['success'] <= phase['tested']
        retained += phase['success']
        left -= phase.get('verified_count', len(phase.get('verified', [])))
        assert phase['remaining'] == left
    assert strategy['unresolved'] == left == 0
    print('Simultaneous endings and receipt agree. Run without --audit to check the cover.')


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
