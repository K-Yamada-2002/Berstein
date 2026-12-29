"""Seven histories, a second rule at 8 and exact coverage down to a quadratic number."""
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

from sources import HERE, s, sources, write, audit
from landings import d, make_plan, RULES
import independent


RECEIPT = HERE / "verification.json"
CUTS = HERE / "holes.txt"
LOW, BOUND = F("4.31174018"), F("4.311740183437423100")
VALUE = (F(3179740675042,737229883569), -F(315266948,737229883569))
SHORT = ((6,), "132", d.C[:-1], "2")
STRONG = RULES[:6] + s.STRONG[6:] + (SHORT,)
SIMPLE = RULES[:5] + (((8,27), "2", d.C, ""), SHORT)
LITERALS = s.LITERALS + ("232"+d.A+"21", "312132"+d.C[:-1]+"2")


def exact(left, right):
    x, y = d.g.arm(left, 10)
    z, w = d.g.arm(right, 10)
    assert (x, y) == (F(113725068,157628797), -F(2,157628797))
    assert (z, w) == (F(2767,4677), -F(2,4677))
    assert (3+x+z, y+w) == VALUE
    return VALUE


def bounds():
    cap, simple = [d.guard.guard(r, exact) for r in (STRONG,SIMPLE)]
    assert cap["ties"] == [[66, 74]] and simple["ties"] == [[57, 64]]
    assert cap["states"] == 120 and simple["states"] == 98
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
    x, y = s.VALUE
    stop = x+y*isqrt(10*den**2)/den
    assert F(".00000396918196587119") < stop+y/den-hi < stop-lo < F(".00000396918196587120")
    return cap, simple, json.loads(json.dumps(words)), other["comparison"]


def headers():
    return [b.splitlines()[0]+b'\n' for b in s.files()]


def history():
    paths = []
    for j, head in enumerate(headers()):
        start, w = head.decode('ascii').split()
        a = tuple(map(int,start.split(',')))
        assert STRONG[6+j] == (a, w+"2", d.C, "")
        paths.append(dict(starts=list(a), path=w))
    assert len(paths) == 7
    assert STRONG[-1] == ((6,), "132", RULES[6][2], RULES[6][3])
    data = CUTS.read_bytes()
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


def prepare(root, cache):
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
    flags = make_plan(root,root/'alarms')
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
        "f4e10fbd6ed756275e7b6d0ab9e3105959fa67f8fdcdc4715d2dc94cea8ae455",
        "57586d8c24300e40b5462104c927e285ada99beeb187346de84f9d027bec3c96",
        "248dae93e1df0fa1cbdf8a2ba93702e3fb1364f2f43e29c7ee79a7db141c4037"]
    prev = json.loads(s.RECEIPT.read_text())
    proof = result["proof"]
    assert proof["inputs"] == prev["proof"]["inputs"] == d.plan.PINS
    assert proof["entry"] == prev["proof"]["entry"]
    assert proof["entry_test"] == [str(LOW), str(d.old.HIGH)]
    entry, = proof["entry"]
    start, stop = map(F, entry["guaranteed"])
    assert start < LOW < BOUND < s.BOUND < d.old.HIGH < stop and entry["cell"] == 62405
    assert bounds() == (proof["guard"], result["simplified"], result["literal"], result["comparison"])
    h = history()
    assert h == result["histories"] and h["cells"] == 825 and h["partial"] == 1038
    assert h["sha256"] == "cc05589db920b2555e2db37ff5206ebec8bae1b376e478b1ee36fc3f3fc53525"
    f = result["forward"]
    assert f == prev["forward"] and f["tests"] == f["hands"] * f["conditions"]
    p, l, t = proof["plan"], result["landings"], proof["strategy"]
    assert p["sha256"] == "d1e1f150e68eb568cadc30bc7e006db99f8b82e2bfd4a6ddb28fe4e4993a0f25"
    assert p["marks_at_four"] == 102557 and l["at_four"] == 101150
    assert l["required"] == sum(l["counts"]) == 872655
    assert t["flags"] == p["flags"] == l["marks"] == 876509 == sum(p["counts"])+p["deleted"]
    assert all(i <= j for i,j in zip(l["counts"], p["counts"]))
    assert t["histories"] == h["exclusions"] == 1653
    rest, saved = t["cells"], 0
    for stage in t["passes"]:
        assert stage["retained"] == saved and stage["success"] <= stage["tested"]
        saved += stage["success"]
        rest -= stage.get("verified_count", len(stage.get("verified", [])))
        assert rest == stage["remaining"]
    assert t["unresolved"] == rest == 0


def run(root, cache, cross=False):
    inputs = prepare(root,cache)
    landings = independent.audit(root,root/'alarms')
    main, forward = write(root,cross)
    paths = []
    for j, data in enumerate(headers()):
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
