"""Two restrictions on the long periodic tails of the eight-rule maximum."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from math import isqrt
import os
from pathlib import Path
import sys
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-28-fork"))
import fork as previous
from bridge import sub, pin, audit

n, d = previous.n, previous.d
EXTRA = (((27,), "", "1123132313231", ""),
         ((32,), "", "32313211312", "2"))
SIMPLE = previous.SIMPLE + EXTRA
STRONG = previous.STRONG + EXTRA
LITERALS = previous.LITERALS + ("2131123132313231", "231323132113122", "331323132113122")
CUTS = HERE / "holes.txt"
RECEIPT = HERE / "verification.json"
LOW = previous.LOW
RULES = SIMPLE
PREVIOUS = previous.RECEIPT
BOUND = F("4.311576607154473969")
VALUE = (F(143262936208814566537,33227501695236687813),
         -F(27172576672276,166137508476183439065))


def make_plan(root, dest):
    return previous.make_plan(root, dest, SIMPLE)


def sources():
    a, b = previous.sources()
    pin(a, "617554e20c16a22c6b0b8fd56a8fa4d0f1e3a250beeb3ae533a1380dac556d90")
    pin(b, "35dcd2cb5f1584b2c41d18f562b8071704372b5cce642c50ba88c4a9bfffe6ca")
    return sub(a, "rules.size()==8", "rules.size()==10"), b


def write(root, cross=False):
    a, b = sources()
    main, forward = root/"main.cpp", root/"forward.cpp"
    main.write_text(audit(a) if cross else a)
    forward.write_text(b)
    return main, forward


def exact(left, right):
    first, second = sorted(d.g.arm(w,10) for w in (left,right))
    assert first == (F(7218730,12228333), -F(2,12228333))
    assert second == (F(1959817363296,2717255221561), -F(2,13586276107805))
    assert (3+first[0]+second[0], first[1]+second[1]) == VALUE
    return VALUE


def bounds():
    cap, simple = [d.guard.guard(r, exact) for r in (STRONG,SIMPLE)]
    assert cap["ties"] == [[60,67]] and simple["ties"] == [[46,54]]
    assert cap["states"] == 117 and simple["states"] == 111
    assert max(map(len, cap["pads"])) <= 4
    words = d.literal.audit(LITERALS, STRONG)
    other = d.literal.audit(LITERALS, SIMPLE)
    assert words["bound"] == other["bound"]
    den = 10**90
    x, y = VALUE
    hi = x+y*isqrt(10*den**2)/den
    lo = hi+y/den
    for a in (cap, simple):
        assert a["exact"] == list(map(str, VALUE))
        assert LOW < BOUND-F(1,10**18) < F(a["lower"]) < lo < hi < F(a["upper"]) < BOUND
    lit = words["bound"]
    assert F(lit["fixed_upper"], lit["denominator"]) < lo
    assert hi < F(lit["arm_upper"], lit["denominator"]) < BOUND
    x, y = map(F, json.loads(PREVIOUS.read_text())["proof"]["guard"]["exact"])
    stop = x+y*isqrt(10*den**2)/den
    assert F("5.81888276130435032e-15") < stop+y/den-hi < stop-lo < F("5.81888276130435033e-15")
    return cap, simple, json.loads(json.dumps(words)), other["comparison"]


def history():
    assert STRONG[:12] == previous.STRONG[:12] and SIMPLE[:6] == previous.SIMPLE[:6]
    return previous.history(CUTS)


def prepare(root, cache):
    return previous.prepare(root, cache, make_plan)


def receipt(inputs, forward, landings, raw):
    updated = dict(inputs)
    updated["guard"], simple, words, comparison = bounds()
    return dict(proof=d.old.report(updated, raw), simplified=simple,
                comparison=comparison, literal=words, histories=history(),
                forward=forward, landings=landings)


def check(result):
    a, b = sources()
    assert [sha256(text.encode()).hexdigest() for text in (a,b,audit(a))] == [
        "f8752cd6521c3fd3cc4eb6c950aad479a25574f6ad59fdb9e3f8ce192b2816e0",
        "35dcd2cb5f1584b2c41d18f562b8071704372b5cce642c50ba88c4a9bfffe6ca",
        "3e9e3f09077ade3984099bc62b17e348c8d1a3bf5d9aa306e242e98e5a5729aa"]
    prev = json.loads(PREVIOUS.read_text())
    proof = result["proof"]
    assert proof["inputs"] == prev["proof"]["inputs"] == d.plan.PINS
    assert proof["entry"] == prev["proof"]["entry"]
    assert proof["entry_test"] == [str(LOW), str(d.old.HIGH)]
    entry, = proof["entry"]
    start, stop = map(F, entry["guaranteed"])
    assert start < LOW < BOUND < previous.BOUND < d.old.HIGH < stop and entry["cell"] == 62405
    assert bounds() == (proof["guard"], result["simplified"], result["literal"], result["comparison"])
    h = history()
    assert h == result["histories"] and h["cells"] <= h["exclusions"]
    assert h["sha256"] == "a6419bcd0d34753e24f961ec4ca5083909bfa4d66a060ac58c23b747c0a2b8c4"
    f = result["forward"]
    assert f == {"states": 117, "contexts": 203, "hands": 2523073, "conditions": 97, "tests": 244738081}
    assert f["tests"] == f["hands"] * f["conditions"]
    p, l, t = proof["plan"], result["landings"], proof["strategy"]
    assert p["sha256"] == "76218da61169e4905e4c208233052846929e1f3357a36d3534ff8d9cbfe2b64f"
    assert p["marks_at_four"] == [103883,6606] and l["at_four"] == [102462, 6577]
    assert l["required"] == sum(l["counts"]) == 920321
    assert t["flags"] == p["flags"] == l["marks"] == 923910 == sum(p["counts"])+p["deleted"]
    assert all(i <= j for i,j in zip(l["counts"], p["counts"]))
    assert t["histories"] == h["exclusions"]
    rest, saved = t["cells"], 0
    for stage in t["passes"]:
        assert stage["retained"] == saved and stage["success"] <= stage["tested"]
        saved += stage["success"]
        rest -= stage.get("verified_count", len(stage.get("verified", [])))
        assert rest == stage["remaining"]
    assert t["unresolved"] == rest == 0


def run(root, cache, cross=False):
    inputs = prepare(root,cache)
    landings = previous.separate.audit(root,root/'alarms',SIMPLE)
    main, forward = write(root,cross)
    paths = []
    for j, data in enumerate(n.headers()):
        path = root/f"past{j}"
        path.write_bytes(data)
        paths.append(path)
    history()
    values = []
    for src in (forward,main):
        exe = src.with_suffix("")
        check_call([os.environ.get("CXX", "c++"), "-std=c++17", "-O3", src, "-o", exe])
        with (root/"alarms").open("rb") as stream:
            values.append(json.loads(check_output(
                [exe, *(root/k for k in d.plan.PINS), *paths, CUTS], stdin=stream)))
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
    parser.add_argument("--cross", action="store_true", help="check the fractional cuts in two ways")
    args = parser.parse_args()
    if args.audit:
        assert not args.cross
        check(json.loads(RECEIPT.read_text()))
        print("Heights, overlap and receipt agree. The cover was not rerun.")
    else:
        with TemporaryDirectory() as tmp:
            print(json.dumps(run(Path(tmp), args.cached_ranks, args.cross), indent=2))
