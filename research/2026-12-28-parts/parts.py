"""Check all initial histories into state 8. The sixth has fractional bans."""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
from math import isqrt
import os
from pathlib import Path
from subprocess import check_call, check_output
import sys
from tempfile import TemporaryDirectory

import build

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(build.ROOT / "2026-12-28-prefixes"))
import prefixes as p

d = p.d
RECEIPT = HERE / "verification.json"
MASK = HERE / "via1.txt"
LOW, BOUND = F("4.31174917"), F("4.311749170127466833")
VALUE = (F(199154818912, 46187996361), -F(1190260, 46187996361))
ROUTES = p.ROUTES + (((1,), "213"),)
STRONG = d.RULES + tuple((s, w+"2", d.C, "") for s, w in ROUTES)
LITERALS = (d.LITERALS[:2] + tuple(w+"2"+d.C for w in ("111213","21213","31213"))
            + d.LITERALS[2:5])


def exact(left, right):
    x, y = d.g.arm(left, 10)
    z, w = d.g.arm(right, 10)
    assert (x, y) == (F(54170, 91757), -F(2, 91757))
    assert (z, w) == (F(363167, 503373), -F(2, 503373))
    assert (3+x+z, y+w) == VALUE
    return VALUE


def bounds():
    cap = d.guard.guard(STRONG, exact)
    words = d.literal.audit(LITERALS, STRONG)
    assert cap["exact"] == list(map(str, VALUE))
    assert cap["left"] == ["1123121123", "1323"]
    assert cap["right"] == ["121123111223", "1323"]
    assert cap["ties"] == [[48, 55]] and max(map(len, cap["pads"])) <= 4
    den = 10**90
    u, v = VALUE
    hi = u + v*isqrt(10*den*den)/den
    lo = hi + v/den
    assert LOW < BOUND-F(1, 10**18) < F(cap["lower"]) < lo < hi < F(cap["upper"]) < BOUND
    lit = words["bound"]
    assert F(lit["fixed_upper"], lit["denominator"]) < lo
    assert hi < F(lit["arm_upper"], lit["denominator"]) < BOUND
    a, b = d.enclose(p.VALUE)
    assert F(".0000055963600149287") < a-hi < b-lo < F(".0000055963600149288")
    return cap, json.loads(json.dumps(words))


def histories():
    data = MASK.read_bytes()
    header, *lines = data.decode("ascii").splitlines()
    assert header == "1 213"
    cells = [tuple(map(int, line.split())) for line in lines]
    # Earlier histories have disjoint global tag ranges except for -1.
    # Disallow any overlap of unconditioned records with this file's
    # unconditioned ones. Within this file each cell occurs just once.
    assert len({a[:2] for a in cells}) == len(lines)
    blocked = set()
    for text in p.files():
        for line in text.decode("ascii").splitlines()[1:]:
            row,z,h,k = map(int,line.split())
            if k == -1:
                blocked.add((row, z))
    counts = Counter()
    partial = Counter()
    for row,z,side,k,l,h in cells:
        assert 0 <= row < 42*42*2*419 and row != 62405 and 0 <= z < 208
        assert side in (0, 1) and -1 <= k <= 3 and 0 <= l < h <= 1024
        assert k >= 0 or (side == 0 and (row,z) not in blocked)
        counts[str(k)] += 1
        if h-l < 1024:
            partial[str(k)] += 1
    assert counts == {"-1":243, "0":7, "2":20, "3":57}
    assert partial == {"-1":243, "0":7, "3":9}
    starts, prefix = ROUTES[-1]
    last = dict(sha256=sha256(data).hexdigest(), starts=list(starts), path=prefix,
                lengths=dict(sorted(counts.items())), partial=dict(sorted(partial.items())))
    return p.histories() + [last]


def files():
    yield from p.files()
    yield MASK.read_bytes()


def receipt(inputs, forward, landings, raw):
    updated = dict(inputs)
    updated["guard"], words = bounds()
    return dict(proof=d.old.report(updated, raw), literal=words,
                histories=histories(), forward=forward, landings=landings)


def check(result):
    assert [sha256(text.encode()).hexdigest() for text in build.sources()] == [
        "8a3c5f6e92c107d77832f0e830257ce144e478d7863a65924c2506ce6d83055a",
        "ee476c5877676376819b7f5a6f903e575f6484d90e3f12a4c0cc527a93659058"]
    prev = json.loads(p.RECEIPT.read_text())
    proof = result["proof"]
    assert proof["inputs"] == prev["proof"]["inputs"] == d.plan.PINS
    assert proof["entry"] == prev["proof"]["entry"]
    assert proof["entry_test"] == [str(LOW), str(d.old.HIGH)]
    entry, = proof["entry"]
    start, stop = map(F, entry["guaranteed"])
    assert start < LOW < BOUND < d.old.HIGH < stop and entry["cell"] == 62405
    cap, words = bounds()
    assert cap == proof["guard"] and words == result["literal"]
    assert histories() == result["histories"]
    f = result["forward"]
    assert f["conditions"] == 91 and f["tests"] == f["hands"]*91
    assert f == dict(states=113, contexts=198, hands=2460059, conditions=91, tests=223865369)
    assert proof["plan"] == prev["proof"]["plan"]
    assert result["landings"] == prev["landings"]
    s = proof["strategy"]
    assert s["flags"] == proof["plan"]["flags"] == result["landings"]["marks"] == 392538
    assert s["histories"] == sum(sum(row["lengths"].values()) for row in result["histories"])
    rest, saved = s["cells"], 0
    assert s["histories"] == 874
    for stage in s["passes"]:
        assert stage["retained"] == saved and stage["success"] <= stage["tested"]
        saved += stage["success"]
        rest -= stage.get("verified_count", len(stage.get("verified", [])))
        assert rest == stage["remaining"]
    assert s["unresolved"] == rest == 0


def run(root, cache, cross=False):
    inputs = d.old.prepare(root, cache, low=LOW, rules=d.RULES, deleted=d.three.DELETE)
    landings = d.landing_audit(root)
    main, forward = build.write(root)
    if cross:
        import crosscheck
        main.write_text(crosscheck.adapt(main.read_text()))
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
