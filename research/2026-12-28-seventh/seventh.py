"""The seventh history and exact noncentral bound, using the sixth replay."""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
from math import isqrt
import os
from pathlib import Path
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory

from source import HERE, p, sources, write


d = p.d
RECEIPT = HERE / "verification.json"
MASK = HERE / "via27.txt"
LOW, BOUND = F("4.31174415"), F("4.311744152619388971")
VALUE = (F(8427089988, 1952457169), -F(8153180, 5857371507))
STRONG = p.STRONG + (((18, 19, 20), "32", d.C, ""),)
SIMPLE = d.RULES + (((8, 27), "2", d.C, ""),)
LITERALS = d.LITERALS[:2] + ("1112132"+d.C, "2132"+d.C)


def exact(left, right):
    v = [d.g.arm(w, 10) for w in (left, right)]
    assert sorted(v) == [(F(7218730, 12228333), -F(2, 12228333)),
                         (F(1043, 1437), -F(2, 1437))]
    assert (3+v[0][0]+v[1][0], v[0][1]+v[1][1]) == VALUE
    return VALUE


def bounds():
    cap = d.guard.guard(STRONG, exact)
    simple = d.guard.guard(SIMPLE, exact)
    assert cap["ties"] == [[57, 63], [59, 65]]
    assert simple["ties"] == [[42, 48], [49, 54]]
    assert cap["states"] == 108 and simple["states"] == 88
    assert max(map(len, cap["pads"])) <= 4
    words = d.literal.audit(LITERALS, STRONG)
    other = d.literal.audit(LITERALS, SIMPLE)
    assert words["bound"] == other["bound"]
    den = 10**90
    x, y = VALUE
    hi = x + y*isqrt(10*den*den)/den
    lo = hi+y/den
    for a in (cap, simple):
        assert a["exact"] == list(map(str, VALUE))
        assert LOW < BOUND-F(1, 10**18) < F(a["lower"]) < lo < hi < F(a["upper"]) < BOUND
    lit = words["bound"]
    assert F(lit["fixed_upper"], lit["denominator"]) < lo
    assert hi < F(lit["arm_upper"], lit["denominator"]) < BOUND
    prev, coeff = p.VALUE
    b = prev + coeff*isqrt(10*den*den)/den
    a = b + coeff/den
    assert F(".0000050175080778621") < a-hi < b-lo < F(".0000050175080778622")
    return cap, simple, json.loads(json.dumps(words)), other["comparison"]


def histories():
    data = MASK.read_bytes()
    header, *lines = data.decode("ascii").splitlines()
    assert header == "18,19,20 3"
    cells = [tuple(map(int, line.split())) for line in lines]
    assert len({a[:2] for a in cells}) == len(lines)
    blocked = set()
    for text in p.files():
        for line in text.decode("ascii").splitlines()[1:]:
            row,z,side,k,*rest = map(int,line.split())
            if k == -1:
                blocked.add((row,z))
    counts, partial = Counter(), Counter()
    for row,z,side,k,l,h in cells:
        assert 0 <= row < 42*42*2*419 and row != 62405 and 0 <= z < 208
        assert side in (0, 1) and -1 <= k <= 1 and 0 <= l < h <= 1024
        assert k >= 0 or (side == 0 and (row,z) not in blocked)
        counts[str(k)] += 1
        if h-l < 1024:
            partial[str(k)] += 1
    assert counts == partial == {"-1":27, "0":12, "1":38}
    last = dict(sha256=sha256(data).hexdigest(), starts=[18,19,20], path="3",
                lengths=dict(sorted(counts.items())), partial=dict(sorted(partial.items())))
    return p.histories() + [last]


def files():
    yield from p.files()
    yield MASK.read_bytes()


def receipt(inputs, forward, landings, raw):
    updated = dict(inputs)
    updated["guard"], simple, words, comparison = bounds()
    return dict(proof=d.old.report(updated, raw), simplified=simple,
                comparison=comparison, literal=words, histories=histories(),
                forward=forward, landings=landings)


def check(result):
    assert [sha256(text.encode()).hexdigest() for text in sources()] == [
        "03a5afb1abad6f699a53a7ad4466a35dd347038e450c26dc77708075a1db5a38",
        "c1b65d3757c6653699ea7355ec2e6143cc37734c1df98627183058958516ee6e"]
    prev = json.loads(p.RECEIPT.read_text())
    proof = result["proof"]
    assert proof["inputs"] == prev["proof"]["inputs"] == d.plan.PINS
    assert proof["entry"] == prev["proof"]["entry"]
    assert proof["entry_test"] == [str(LOW), str(d.old.HIGH)]
    entry, = proof["entry"]
    start, stop = map(F, entry["guaranteed"])
    assert start < LOW < BOUND < d.old.HIGH < stop and entry["cell"] == 62405
    assert bounds() == (proof["guard"], result["simplified"],
                        result["literal"], result["comparison"])
    assert histories() == result["histories"]
    f = result["forward"]
    assert f == dict(states=124, contexts=217, hands=2697170, conditions=104, tests=280505680)
    assert f["tests"] == f["hands"] * f["conditions"]
    assert proof["plan"] == prev["proof"]["plan"]
    assert result["landings"] == prev["landings"]
    s = proof["strategy"]
    assert s["flags"] == proof["plan"]["flags"] == result["landings"]["marks"] == 392538
    assert s["histories"] == sum(sum(row["lengths"].values()) for row in result["histories"])
    rest, saved = s["cells"], 0
    assert s["histories"] == 951
    for stage in s["passes"]:
        assert stage["retained"] == saved and stage["success"] <= stage["tested"]
        saved += stage["success"]
        rest -= stage.get("verified_count", len(stage.get("verified", [])))
        assert rest == stage["remaining"]
    assert s["unresolved"] == rest == 0

def run(root, cache, cross=False):
    inputs = d.old.prepare(root, cache, low=LOW, rules=d.RULES, deleted=d.three.DELETE)
    landings = d.landing_audit(root)
    main, forward = write(root, cross)
    paths = []
    for i, contents in enumerate(files()):
        path = root/f"past{i}"
        path.write_bytes(contents)
        paths.append(path)
    histories()
    values = []
    for src in (forward,main):
        exe = src.with_suffix("")
        check_call([os.environ.get("CXX", "c++"), "-std=c++17", "-O3", src, "-o", exe])
        with (root/"alarms").open("rb") as stream:
            values.append(json.loads(check_output(
                [exe, *(root/k for k in d.plan.PINS), *paths], stdin=stream)))
    result = receipt(inputs, values[0], landings, values[1])
    check(result)
    return result


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--audit", action="store_true", help="receipt and heights only")
    mode.add_argument("--cached-ranks", type=Path)
    parser.add_argument("--cross", action="store_true", help="extra checks inside the cover replay")
    args = parser.parse_args()
    if args.audit:
        assert not args.cross
        check(json.loads(RECEIPT.read_text()))
        print("Heights, overlap and receipt agree. The cover was not rerun.")
    else:
        with TemporaryDirectory() as tmp:
            print(json.dumps(run(Path(tmp), args.cached_ranks, args.cross), indent=2))
