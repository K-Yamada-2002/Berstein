"""Replay with the two incoming 2-edges from states 2 and 3 at state 4."""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
import os
from pathlib import Path
from subprocess import check_call, check_output
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "2026-12-28-detours"
sys.path.insert(0, str(BASE))
import detours as d

RECEIPT = HERE / "verification.json"
MASK = HERE / "via23.txt"
LOW, BOUND = F("4.31175476"), F("4.311754766487481762")
VALUE = (F(406236653857, 94214310918), -F(1, 187166), -F(2, 503373))
ROUTES = d.ROUTES + (((2, 3), "213"),)
STRONG = d.RULES + tuple((s, p+"2", d.C, "") for s, p in ROUTES)
LITERALS = d.LITERALS + ("21112132"+d.C, "31112132"+d.C)


def exact(left, right):
    x, y = d.g.arm(left, 165)
    z, w = d.g.arm(right, 10)
    assert (x, y) == (F(110497, 187166), -F(1, 187166))
    assert (z, w) == (F(363167, 503373), -F(2, 503373))
    assert (3+x+z, y, w) == VALUE
    return VALUE


def bounds():
    cap = d.guard.guard(STRONG, exact)
    words = d.literal.audit(LITERALS, STRONG)
    assert cap["exact"] == list(map(str, VALUE))
    assert cap["left"] == ["1123121111131", "1131"]
    assert cap["right"] == ["121123111223", "1323"]
    assert cap["ties"] == [[48, 55]] and max(map(len, cap["pads"])) <= 4
    lo, hi = d.enclose(VALUE)
    assert LOW < BOUND-F(1, 10**18) < F(cap["lower"]) < lo < hi < F(cap["upper"]) < BOUND
    lit = words["bound"]
    assert F(lit["fixed_upper"], lit["denominator"]) < lo
    assert hi < F(lit["arm_upper"], lit["denominator"]) < BOUND
    a, b = d.enclose(d.VALUE)
    assert F(".0000034836372356397") < a-hi < b-lo < F(".0000034836372356398")
    return cap, json.loads(json.dumps(words))


def histories():
    data = MASK.read_bytes()
    header, *lines = data.decode("ascii").splitlines()
    assert header == "2,3 213"
    cells = {tuple(map(int, line.split())) for line in lines}
    assert len(cells) == len(lines)
    for row, z, side, k in cells:
        assert 0 <= row < 42*42*2*419 and row != 62405 and 0 <= z < 208
        assert side in (0, 1) and -1 <= k <= 3
    counts = Counter(str(k) for *_, k in cells)
    starts, prefix = ROUTES[-1]
    assert counts == {"0": 8, "2": 20, "3": 58, "-1": 107}
    last = dict(sha256=sha256(data).hexdigest(), starts=list(starts), path=prefix,
                lengths=dict(sorted(counts.items())))
    return d.histories() + [last]


def files():
    yield from d.files()
    yield MASK.read_bytes()


def receipt(inputs, forward, landings, raw):
    updated = dict(inputs)
    updated["guard"], words = bounds()
    return dict(proof=d.old.report(updated, raw), literal=words,
                histories=histories(), forward=forward, landings=landings)


def check(result):
    assert sha256(d.source().encode()).hexdigest() == "ae856bd96c1afee4cf6c2fc0939ad5064e60a0f506fb03de7586d0e48992233a"
    assert d.plan.filehash(BASE/"forest.hpp") == "6aabcbc71c9cecbc8f28caf0be096099f2cafcde04db748958251a7e0364e175"
    prev = json.loads(d.RECEIPT.read_text())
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
    assert f["conditions"] == 76 and f["tests"] == f["hands"]*76
    assert f == dict(states=102, contexts=179, hands=2222948, conditions=76, tests=168944048)
    assert proof["plan"] == prev["proof"]["plan"]
    assert result["landings"] == prev["landings"]
    s = proof["strategy"]
    assert s["flags"] == proof["plan"]["flags"] == result["landings"]["marks"] == 392538
    assert s["histories"] == sum(sum(row["lengths"].values()) for row in result["histories"])
    rest, saved = s["cells"], 0
    assert (rest, s["refused"], s["histories"]) == (3486, 3675, 547)
    for stage in s["passes"]:
        assert stage["retained"] == saved and stage["success"] <= stage["tested"]
        saved += stage["success"]
        rest -= stage.get("verified_count", len(stage.get("verified", [])))
        assert rest == stage["remaining"]
    assert s["unresolved"] == rest == 0


def run(root, cache):
    inputs = d.old.prepare(root, cache, low=LOW, rules=d.RULES, deleted=d.three.DELETE)
    landings = d.landing_audit(root)
    (root/"main.cpp").write_text(d.source())
    (root/"forward.cpp").write_bytes((HERE/"forward.cpp").read_bytes())
    paths = []
    for i, contents in enumerate(files()):
        path = root/f"past{i}"
        path.write_bytes(contents)
        paths.append(path)
    histories()
    values = []
    for name in ("forward", "main"):
        exe = root/name
        check_call([os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-I", BASE,
                    root/(name+".cpp"), "-o", exe])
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
    args = parser.parse_args()
    if args.audit:
        check(json.loads(RECEIPT.read_text()))
        print("Heights, overlap and receipt agree. The cover was not rerun.")
    else:
        with TemporaryDirectory() as tmp:
            print(json.dumps(run(Path(tmp), args.cached_ranks), indent=2))
