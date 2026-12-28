"""Three source paths, two history labels, and a bound with two radicals."""
import argparse
from fractions import Fraction as F
import json
from math import isqrt
import os
from pathlib import Path
from subprocess import check_call, check_output
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "2026-12-28-two-pasts"
sys.path.insert(0, str(BASE))
import two as prior
from two import plan, guard, literal, audit, old, three, shift

RECEIPT = HERE / "verification.json"
LOW, BOUND = F("4.31177286"), F("4.311772865443973885")
RULES = three.RULES[:4] + (((8, 11, 22, 27),) + three.RULES[4][1:], three.RULES[5])
STRONG = RULES + (shift.STRENGTHENED[6], ((5, 6), "12132", shift.CORE, ""))
LITERALS = prior.LITERALS + ("21132" + RULES[4][2] + "21", "21212132" + shift.CORE)
VALUE = (F(54874265423, 12726276186), -F(1, 126410), -F(2, 503373))


def sources():
    for path, h in [
        ("two.hpp", "f1d3a32b08335388c090f9352dcc87a0eeffeacb6604a0ef720d602cdd78f21e"),
        ("forward.cpp", "a23e44b791cbb9f104299328b99baa2f2a399aaf1ff7af60bded09de669fe83a"),
        ("generate.py", "8cd6fc0cc8879b2c46b7fe3c195c04b8ea97edc9ee927d41761882182d889408"),
    ]:
        assert plan.filehash(BASE / path) == h
    main = prior.generate.source()
    forward = (BASE / "forward.cpp").read_text()
    old_header, old_start = '#include "two.hpp"', '(j==6?start:0)'
    assert main.count(old_header) == forward.count(old_start) == 1
    return {"main": main.replace(old_header, '#include "grouped.hpp"'),
            "forward": forward.replace(old_start, '(j==6?start:j==5?(1ULL<<16):0)')}


def arm(path, m):
    # Evaluate one tail in Q(sqrt(m)) by reading its prefix backwards.
    prefix, period = path
    a, b, c, d = guard.q.matrix(period)
    delta = (d-a)**2 + 4*b*c
    n = isqrt(delta//m)
    assert c > 0 and n*n*m == delta and delta > (d-a)**2
    x, y = F(a-d, 2*c), F(n, 2*c)
    for k in reversed(prefix):
        norm = (x+k)**2 - m*y*y
        x, y = (x+k)/norm, -y/norm
    return x, y


def exact(left, right):
    x, y = arm(left, 165)
    z, w = arm(right, 10)
    assert (x, y) == (F(14927, 25282), -F(1, 126410))
    assert (z, w) == (F(363167, 503373), -F(2, 503373))
    assert (3+x+z, y, w) == VALUE
    return VALUE


def bounds():
    cap = guard.guard(STRONG, exact)
    words = literal.audit(LITERALS, STRONG)
    assert cap["exact"] == list(map(str, VALUE))
    assert cap["left"] == ["11231212111", "3111"]
    assert cap["right"] == ["121123111223", "1323"]
    assert cap["ties"] == [[47, 54]] and max(map(len, cap["pads"])) <= 4
    den = 10**90
    u, v, w = VALUE
    hi = u + (v*isqrt(165*den**2) + w*isqrt(10*den**2))/den
    lo = hi + (v+w)/den
    assert LOW < BOUND-F(1, 10**18) < F(cap["lower"]) < lo < hi < F(cap["upper"]) < BOUND
    lit = words["bound"]
    assert F(lit["fixed_upper"], lit["denominator"]) < lo
    assert hi < F(lit["arm_upper"], lit["denominator"]) < BOUND
    a, b = audit.endpoints(prior.A, prior.B, prior.D)
    assert F(".00000143793910442902522") < a-hi < b-lo < F(".00000143793910442902523")
    return cap, json.loads(json.dumps(words))


def histories():
    records = prior.histories()
    assert records[0]["path"] == "13" and records[1]["path"] == "1213"
    assert STRONG[6] == ((6,), "132", RULES[5][2], "")
    assert STRONG[7] == ((5, 6), "12132", RULES[5][2], "")
    for rec, starts in zip(records, ([6], [5, 6])):
        assert rec.pop("start") == 6
        rec["starts"] = starts
    return records


def receipt(inputs, forward, landings, raw):
    updated = dict(inputs)
    updated["guard"], words = bounds()
    return dict(proof=old.report(updated, raw), literal=words,
                histories=histories(), forward=forward, landings=landings)


def check(result):
    sources()
    prev = json.loads(prior.RECEIPT.read_text())
    proof = result["proof"]
    assert proof["inputs"] == prev["proof"]["inputs"] == plan.PINS
    assert proof["entry"] == prev["proof"]["entry"]
    assert proof["entry_test"] == [str(LOW), str(old.HIGH)]
    entry, = proof["entry"]
    start, stop = map(F, entry["guaranteed"])
    assert start < LOW < BOUND < old.HIGH < stop and entry["cell"] == 62405
    cap, words = bounds()
    assert cap == proof["guard"] and words == result["literal"]
    assert histories() == result["histories"]
    assert result["forward"] == dict(states=62, contexts=108, hands=1334290, tests=40028700)
    marks, alt = proof["plan"], result["landings"]
    assert marks == dict(prev["proof"]["plan"],
                         sha256="2ca0bbc0a391d8ce16e681bed65897dfe2d1e9be815d5c16d04518411d6d9de4")
    assert alt == dict(prev["landings"],
                       plan_sha256="cf34e605e70e5a7c48ec99f216f43421dc7aed87e6fcd4ae3737846589d7d615")
    assert len(alt["counts"]) == len(marks["counts"]) == 6
    assert all(a <= b for a, b in zip(alt["counts"], marks["counts"]))
    assert alt["required"] == sum(alt["counts"])
    strategy = proof["strategy"]
    assert strategy["flags"] == marks["flags"] == alt["marks"] == 392538
    assert strategy["histories"] == 146
    rest, saved = strategy["cells"], 0
    assert rest == 3286 <= strategy["refused"]+146
    for stage in strategy["passes"]:
        assert stage["retained"] == saved and stage["success"] <= stage["tested"]
        saved += stage["success"]
        rest -= stage.get("verified_count", len(stage.get("verified", [])))
        assert rest == stage["remaining"]
    assert strategy["unresolved"] == rest == 0


def run(root, cache):
    inputs = old.prepare(root, cache, low=LOW, rules=RULES, deleted=three.DELETE)
    for name, source in sources().items():
        (root / (name+".cpp")).write_text(source)
    values = []
    for name in ("forward", "main"):
        exe = root / name
        check_call([os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-I", HERE,
                    "-I", BASE, root / (name+".cpp"), "-o", exe])
        with (root / "alarms").open("rb") as stream:
            values.append(json.loads(check_output(
                [exe, *(root/k for k in plan.PINS), shift.MASK, prior.LONG], stdin=stream)))
    result = receipt(inputs, values[0], shift.landing_audit(root), values[1])
    check(result)
    return result


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--audit", action="store_true", help="receipt and heights only")
    mode.add_argument("--cached-ranks", type=Path)
    args = parser.parse_args()
    if args.audit:
        check(json.loads(RECEIPT.read_text()))
        print("Heights, overlap and receipt agree. The cover was not rerun.")
    else:
        with TemporaryDirectory() as tmp:
            print(json.dumps(run(Path(tmp), args.cached_ranks), indent=2))
