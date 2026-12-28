"""Two extra paths, including activation by 1 from state 19."""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
from math import isqrt
import os
from pathlib import Path
from shutil import copyfile
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory

from bridge import HERE, n, sources, write, audit
from signals import d, make_plan, RULES, EXTRA
import separate

RECEIPT = HERE / "verification.json"
CUTS = HERE / "holes.txt"
PREVIOUS = n.RECEIPT
LOW, BOUND = F("4.31157660"), F("4.311576607154479788")
VALUE = (F(7214205326569,1673215032723), -F(13322981,6692860130892))
STRONG = n.STRONG + EXTRA
SIMPLE = RULES
LITERALS = n.LITERALS + ("23132113121122","33132113121122","2211213112313")


def exact(left, right):
    first, second = sorted([d.g.arm(w,10) for w in (left, right)])
    assert first == (F(7218730,12228333), -F(2,12228333))
    assert second == (F(98690,136831), -F(1,547324))
    assert (3+first[0]+second[0], first[1]+second[1]) == VALUE
    return VALUE


def bounds():
    cap, simple = [d.guard.guard(r, exact) for r in (STRONG,SIMPLE)]
    assert cap["ties"] == [[52,57],[56,61]] and simple["ties"] == [[44,50],[47,52]]
    assert cap["states"] == 93 and simple["states"] == 87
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
    assert F(".00009112308917587788") < stop+y/den-hi < stop-lo < F(".00009112308917587789")
    return cap, simple, json.loads(json.dumps(words)), other["comparison"]


def history(cuts=CUTS):
    paths = []
    for j, head in enumerate(n.headers()):
        start, w = head.decode('ascii').split()
        a = tuple(map(int,start.split(',')))
        assert STRONG[5+j] == (a, w+"2", d.C[:9], "")
        paths.append(dict(starts=list(a), path=w))
    assert len(paths) == 7
    assert SIMPLE[5] == ((8,27), "2", d.C[:9], "")
    data = cuts.read_bytes()
    seen, counts, parts = set(), Counter(), Counter()
    for line in data.decode('ascii').splitlines():
        i,z,h,j,k,l,r = map(int,line.split())
        assert 0 <= i < 42*42*2*419 and i != 62405 and 0 <= z < 208
        assert h in (0,1) and 0 <= j < 7 and -1 <= k <= len(paths[j]["path"])
        assert 0 <= l < r <= 1024
        assert k >= 0 or (j,h) == (0,0)
        key = i,z,h,j,k
        assert key not in seen
        seen.add(key)
        counts[j,k] += 1
        if r-l < 1024:
            parts[j,k] += 1
    for j,row in enumerate(paths):
        row["counts"] = {str(k):counts[j,k] for i,k in sorted(counts) if i == j}
        row["partial"] = {str(k):parts[j,k] for i,k in sorted(parts) if i == j}
    return dict(routes=paths, exclusions=len(seen), partial=sum(parts.values()),
                cells=len({(i,z) for i,z,*_ in seen}), sha256=sha256(data).hexdigest())


def prepare(root, cache, generate=make_plan):
    # Same table and independently verified layer reports as in the
    # escape replay, with a new lower test point and a different plan.
    plan, pitch = d.plan, d.old.pitch
    proof = json.loads((plan.OLD/'branch/verification.json').read_text())
    independent_rank = json.loads((plan.OLD/'independent-2026-12-25/four-recomputed.json').read_text())
    assert independent_rank['early'] == plan.PINS['lowres']
    assert proof['sha256'] == independent_rank['source'] == plan.PINS['bres']
    if cache is None:
        assert pitch.replay.replay(root, early=True) == proof
    else:
        for f in ('bres', 'lowres'):
            copyfile(cache/f, root/f)
    cfg, _, bind, _, _ = pitch.replay.base.data(root)
    assert cfg['roots'][0] == ['111111','1231']
    assert bind.side('111111')[0] == 1 and bind.side('1231')[0] == 32
    entry = bind.chain(cfg['roots'][:1], LOW, d.old.HIGH)
    assert entry == proof['entry'] == independent_rank['entry'] and entry[0]['cell'] == 62405
    flags = generate(root,root/'alarms')
    return dict(inputs=plan.PINS, entry=entry, entry_test=[str(LOW),str(d.old.HIGH)], plan=flags)


def receipt(inputs, forward, landings, raw):
    updated = dict(inputs)
    updated["guard"], simple, words, comparison = bounds()
    return dict(proof=d.old.report(updated, raw), simplified=simple,
                comparison=comparison, literal=words, histories=history(),
                forward=forward, landings=landings)


def check(result):
    a, b = sources()
    assert [sha256(text.encode()).hexdigest() for text in (a,b,audit(a))] == [
        "617554e20c16a22c6b0b8fd56a8fa4d0f1e3a250beeb3ae533a1380dac556d90",
        "35dcd2cb5f1584b2c41d18f562b8071704372b5cce642c50ba88c4a9bfffe6ca",
        "671d82eaead10f1f6fbe26ed54c6a5d211eed5eabc97e3a33456c17206765164"]
    prev = json.loads(PREVIOUS.read_text())
    proof = result["proof"]
    assert proof["inputs"] == prev["proof"]["inputs"] == d.plan.PINS
    assert proof["entry"] == prev["proof"]["entry"]
    assert proof["entry_test"] == [str(LOW), str(d.old.HIGH)]
    entry, = proof["entry"]
    start, stop = map(F, entry["guaranteed"])
    assert start < LOW < BOUND < n.BOUND < d.old.HIGH < stop and entry["cell"] == 62405
    assert bounds() == (proof["guard"], result["simplified"], result["literal"], result["comparison"])
    h = history()
    assert h == result["histories"] and h["cells"] <= h["exclusions"]
    assert h["sha256"] == "fdb9502753921e5c7cba3f8b8efce7a1bd9149bc06d6e9a9ce7aa46b68e1b2e3"
    f = result["forward"]
    assert f == {"states": 117, "contexts": 203, "hands": 2523073, "conditions": 97, "tests": 244738081}
    assert f["tests"] == f["hands"] * f["conditions"]
    p, l, t = proof["plan"], result["landings"], proof["strategy"]
    assert p["sha256"] == "7820f3d63f716aae77def79199096e541d1da4cf093e87a7a49a0fb83472a2d5"
    assert p["marks_at_four"] == [103883,6606] and l["at_four"] == [102462, 6577]
    assert l["required"] == sum(l["counts"]) == 883765
    assert t["flags"] == p["flags"] == l["marks"] == 887274 == sum(p["counts"])+p["deleted"]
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
    landings = separate.audit(root,root/'alarms')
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
