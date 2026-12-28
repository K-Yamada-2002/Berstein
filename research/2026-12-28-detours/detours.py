"""Four simultaneous past conditions, a forward audit and a closed-cover replay."""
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

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "2026-12-28-grouped"
sys.path.insert(0, str(BASE))
import grouped as g
from grouped import guard, literal, old, plan, prior, shift, three

RECEIPT = HERE / "verification.json"
LOW, BOUND = F("4.31175825"), F("4.311758250124717402")
VALUE = (F(1437321385, 333232926), -F(1, 8606), -F(2, 503373))
A, C = "1121311231", "1131211231"
RULES = three.RULES[:4] + (
    ((8, 11, 13, 22, 27), "2", A, "21"),
    ((8, 27), "2", C, "2,113,1121"),
)
ROUTES = (((6,), "13"), ((5, 6), "1213"), ((4,), "1213"), ((18, 19, 20), "213"))
STRONG = RULES + tuple((starts, prefix+"2", C, "") for starts, prefix in ROUTES)
LITERALS = (
    "1132"+A+"21", "2132"+A+"21",
    "2132"+C+"2", "2132"+C+"113", "2132"+C+"1121",
    "312132"+C, "212132"+C,
)


def source():
    text = g.sources()["main"]
    assert sha256(text.encode()).hexdigest() == "98b2ee3e61df42e6167570f96343d22b3ad54cb79b6df32af7f4cc21906331ac"
    for a, b in (
        ('#include "grouped.hpp"', '#include "forest.hpp"'),
        ('        check(n<=20,"limit");\n', ''),
        ('1<<(n+1)', 'hist.mask(n)'),
        ('(1<<(a[2]+1))', 'hist.mask(a[2])'),
        ('argc==7,"usage: check chart rows bres lowres short long < plan"',
         'argc>=6,"usage: check chart rows bres lowres histories... < plan"'),
        ('r.source==set<int>{8}', 'r.source.count(8)'),
        ('        int start;\n        string w;', '        string start,w;'),
    ):
        assert text.count(a) == 1
        text = text.replace(a, b)
    assert text.count('j<2;j++') == 2
    return text.replace('j<2;j++', 'j<argc-5;j++')


def exact(left, right):
    x, y = g.arm(left, 165)
    z, w = g.arm(right, 10)
    assert (x, y) == (F(5093, 8606), -F(1, 8606))
    assert (z, w) == (F(363167, 503373), -F(2, 503373))
    assert (3+x+z, y, w) == VALUE
    return VALUE


def enclose(value):
    d = 10**90
    u, v, w = value
    assert v < 0 and w < 0
    b = u + (v*isqrt(165*d*d) + w*isqrt(10*d*d))/d
    return b + (v+w)/d, b


def bounds():
    cap = guard.guard(STRONG, exact)
    words = literal.audit(LITERALS, STRONG)
    assert cap["exact"] == list(map(str, VALUE))
    assert cap["left"] == ["112312111", "3111"] and cap["right"] == ["121123111223", "1323"]
    assert cap["ties"] == [[47, 54]] and max(map(len, cap["pads"])) <= 4
    lo, hi = enclose(VALUE)
    assert LOW < BOUND-F(1, 10**18) < F(cap["lower"]) < lo < hi < F(cap["upper"]) < BOUND
    lit = words["bound"]
    assert F(lit["fixed_upper"], lit["denominator"]) < lo
    assert hi < F(lit["arm_upper"], lit["denominator"]) < BOUND
    a, b = enclose(g.VALUE)
    assert F(".00001461531925648322900") < a-hi < b-lo < F(".00001461531925648322901")
    return cap, json.loads(json.dumps(words))


def files():
    yield shift.MASK.read_bytes()
    yield prior.LONG.read_bytes().replace(b"6 1213\n", b"5,6 1213\n")
    yield (HERE/"via4.txt").read_bytes()
    yield (HERE/"via18.txt").read_bytes()


def histories():
    records, sets = [], []
    for (starts, prefix), data in zip(ROUTES, files(), strict=True):
        header, *lines = data.decode("ascii").splitlines()
        assert header == ",".join(map(str, starts))+" "+prefix
        cells = {tuple(map(int, line.split())) for line in lines}
        assert len(cells) == len(lines)
        for row, z, side, k in cells:
            assert 0 <= row < 42*42*2*419 and row != 62405 and 0 <= z < 208
            assert side in (0, 1) and -1 <= k <= len(prefix)
        counts = Counter(str(k) for *_, k in cells)
        records.append(dict(sha256=sha256(data).hexdigest(), starts=list(starts), path=prefix,
                            lengths=dict(sorted(counts.items()))))
        sets.append(cells)
    short, both, first, third = sets
    assert [len(s) for s in sets] == [70, 76, 132, 76]
    assert both < first and Counter(k for *_, k in first-both) == {-1: 33, 0: 13, 1: 10}
    assert third == {(i, z, h, k-1) for i, z, h, k in both}
    assert {(i, z, h, k+1) for i, z, h, k in short} < third
    return records


def landing_audit(root):
    lines = (root/"alarms").read_bytes().splitlines(keepends=True)
    assert lines[7] == b"2 8 27 2 1131211231 2,113,1121\n"
    lines[7] = b"2 8 27 2 1131211231 -\n"
    path = root/"no-post"
    path.write_bytes(b"".join(lines))
    return shift.audit_landings.audit(root, path)


def receipt(inputs, forward, landings, raw):
    updated = dict(inputs)
    updated["guard"], words = bounds()
    return dict(proof=old.report(updated, raw), literal=words,
                histories=histories(), forward=forward, landings=landings)


def check(result):
    assert sha256(source().encode()).hexdigest() == "ae856bd96c1afee4cf6c2fc0939ad5064e60a0f506fb03de7586d0e48992233a"
    prev = json.loads(g.RECEIPT.read_text())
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
    assert result["forward"] == dict(states=88, contexts=154, hands=1908929, conditions=61,
                                     tests=116444669)
    marks, alt = proof["plan"], result["landings"]
    assert marks == dict(prev["proof"]["plan"],
                         sha256="c7e3d44d9b6dddf54619c779a6174c774d7026784d0c5bc6d7d8234f0df2e6c0")
    assert alt["plan_sha256"] == "aacd645c025339559799c48fe890594d7ffafdb23c6121166c17b3760507363d"
    assert len(alt["counts"]) == len(marks["counts"]) == 6
    assert all(a <= b for a, b in zip(alt["counts"], marks["counts"]))
    assert alt["required"] == sum(alt["counts"])
    s = proof["strategy"]
    assert s["flags"] == marks["flags"] == alt["marks"] == 392538
    assert s["histories"] == sum(sum(row["lengths"].values()) for row in result["histories"]) == 354
    rest, saved = s["cells"], 0
    assert 0 < rest <= s["refused"]+354
    for stage in s["passes"]:
        assert stage["retained"] == saved and stage["success"] <= stage["tested"]
        saved += stage["success"]
        rest -= stage.get("verified_count", len(stage.get("verified", [])))
        assert rest == stage["remaining"]
    assert s["unresolved"] == rest == 0


def run(root, cache):
    inputs = old.prepare(root, cache, low=LOW, rules=RULES, deleted=three.DELETE)
    landings = landing_audit(root)
    (root/"main.cpp").write_text(source())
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
        check_call([os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-I", HERE,
                    root/(name+".cpp"), "-o", exe])
        with (root/"alarms").open("rb") as stream:
            values.append(json.loads(check_output(
                [exe, *(root/k for k in plan.PINS), *paths], stdin=stream)))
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
