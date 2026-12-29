"""Reproduce an incomplete eleven-rule trial. The table did not close."""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
from math import isqrt
import os
from pathlib import Path
from shutil import copyfile
from subprocess import check_call, run as execute
from tempfile import TemporaryDirectory

from build_run import HERE, fork, sources, write, audit
n = fork.n
from marks import d, make_plan, RULES, EXTRA
import opposite

RECEIPT = HERE / "incomplete.json"
CUTS = HERE / "holes.txt"
PREVIOUS = fork.RECEIPT
LOW, BOUND = F("4.31135005"), F("4.311350055452570359")
VALUE = (F(87886987,19977326), -F(1,547324), -F(1,146))
STRONG = (RULES[:5]+fork.STRONG[5:12]+RULES[6:8]+
          tuple((i,w,EXTRA[0][2],"2") for i,w,_,_ in fork.STRONG[5:12])+RULES[9:])
SIMPLE = RULES
LITERALS = (tuple(w[:-1] for w in fork.LITERALS[:4])+fork.LITERALS[4:]+
            tuple(fork.LITERALS[i][:-1]+"2" for i in (4,5,8))+("1132113121123",))


def exact(left,right):
    # The two orders occur. Identify the field through the periodic part.
    def eval_one(arm):
        a,b,c,d0 = d.guard.q.matrix(arm[1])
        disc = (a-d0)**2+4*b*c
        m = 10 if disc==1440 else 165
        return m,d.g.arm(arm,m)
    terms = dict(eval_one(w) for w in (left,right))
    x,y = terms[10]
    z,w = terms[165]
    assert (x,y)==(F(98690,136831),-F(1,547324))
    assert (z,w)==(F(99,146),-F(1,146))
    assert (3+x+z,y,w)==VALUE
    return VALUE


def bounds():
    cap, simple = [d.guard.guard(r, exact) for r in (STRONG,SIMPLE)]
    assert cap["ties"] == [[51,57],[55,61]] and simple["ties"] == [[46,53],[49,56]]
    assert cap["states"] == 93 and simple["states"] == 87
    assert max(map(len, cap["pads"])) <= 4
    words = d.literal.audit(LITERALS, STRONG)
    other = d.literal.audit(LITERALS, SIMPLE)
    assert words["bound"] == other["bound"]
    den = 10**90
    x,y,w = VALUE
    hi = x+y*isqrt(10*den**2)/den+w*isqrt(165*den**2)/den
    lo = hi+(y+w)/den
    for a in (cap, simple):
        assert a["exact"] == list(map(str, VALUE))
        assert LOW < BOUND-F(1,10**18) < F(a["lower"]) < lo < hi < F(a["upper"]) < BOUND
    lit = words["bound"]
    assert F(lit["fixed_upper"], lit["denominator"]) < lo
    assert hi < F(lit["arm_upper"], lit["denominator"]) < BOUND
    x, y = map(F, json.loads(PREVIOUS.read_text())["proof"]["guard"]["exact"])
    stop = x+y*isqrt(10*den**2)/den
    assert F(".00022655170190942892") < stop+y/den-hi < stop-lo < F(".00022655170190942893")
    return cap, simple, json.loads(json.dumps(words)), other["comparison"]


def history():
    paths = []
    for j, head in enumerate(n.headers()):
        start, w = head.decode('ascii').split()
        a = tuple(map(int,start.split(',')))
        assert STRONG[5+j] == (a, w+"2", d.C[:9], "")
        assert STRONG[14+j] == (a, w+"2", d.C[:8], "2")
        paths.append(dict(starts=list(a), path=w))
    assert len(paths) == 7
    assert SIMPLE[5] == ((8,27), "2", d.C[:9], "")
    assert SIMPLE[8] == ((8,27), "2", d.C[:8], "2")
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
    assert raw["unresolved"] == 1533
    return dict(status="INCOMPLETE", trial=d.plan.four.compact(dict(**updated, strategy=raw)),
                simplified=simple,
                comparison=comparison, literal=words, histories=history(),
                forward=forward, landings=landings)


def check(result):
    a, b = sources()
    assert [sha256(text.encode()).hexdigest() for text in (a,b,audit(a))] == [
        "f3824b4d0a7801dc57837e0110cb14d5451e34d2fdfa54c12534f667d9f726d2",
        "96a95c36e1ed4ef48c895642be2d1ec7c83de35fd7dff6532d88d8cb2eb5b985",
        "670d29790b786ef228dcaa19ebe0818fbbc487133f1656275b9f81e761301042"]
    prev = json.loads(PREVIOUS.read_text())
    assert result["status"] == "INCOMPLETE"
    proof = result["trial"]
    assert proof["inputs"] == prev["proof"]["inputs"] == d.plan.PINS
    assert proof["entry"] == prev["proof"]["entry"]
    assert proof["entry_test"] == [str(LOW), str(d.old.HIGH)]
    entry, = proof["entry"]
    start, stop = map(F, entry["guaranteed"])
    assert start < LOW < BOUND < fork.BOUND < d.old.HIGH < stop and entry["cell"] == 62405
    assert bounds() == (proof["guard"], result["simplified"], result["literal"], result["comparison"])
    h = history()
    assert h == result["histories"] and h["cells"] <= h["exclusions"]
    assert h["sha256"] == "0f82ddf68451104ecc3f964cf5a688140ee465e17a68eecfc36c4312be632a47"
    f = result["forward"]
    assert f == {"states": 117, "contexts": 203, "hands": 2523073, "conditions": 97, "tests": 244738081}
    assert f["tests"] == f["hands"] * f["conditions"]
    p, l, t = proof["plan"], result["landings"], proof["strategy"]
    assert p["sha256"] == "587950b23f475a37490331863f15b54149a739a24dfa4e1d347ee9717db44d21"
    assert p["marks_at_four"] == [103883,6606,273579,132085,103883]
    assert l["at_four"] == [102462,6577,272521,131716,102462]
    assert p["marks_at_three"] == [151321,38054] and l["at_three"] == [149339,37859]
    assert l["required"] == sum(l["counts"]) == 2503195
    assert t["flags"] == p["flags"] == l["marks"] == 2512758 == sum(p["counts"])+p["deleted"]
    assert all(i <= j for i,j in zip(l["counts"], p["counts"]))
    assert t["histories"] == h["exclusions"]
    rest, saved = t["cells"], 0
    for stage in t["passes"]:
        assert stage["retained"] == saved and stage["success"] <= stage["tested"]
        saved += stage["success"]
        rest -= stage.get("verified_count", len(stage.get("verified", [])))
        assert rest == stage["remaining"]
    assert t["unresolved"] == rest == 1533
    assert [phase["remaining"] for phase in t["passes"]] == [
        10239,9722,8492,3855,3451,1806,1533]


def run(root, cache, cross=False):
    inputs = prepare(root,cache)
    landings = opposite.audit(root,root/'alarms')
    main, forward = write(root,cross)
    paths = []
    for j, data in enumerate(n.headers()):
        path = root/f"p{j}"
        path.write_bytes(data)
        paths.append(path)
    history()
    values = []
    for src in (forward,main):
        exe = src.with_suffix("")
        check_call([os.environ.get("CXX", "c++"), "-std=c++17", "-O3", src, "-o", exe])
        with (root/"alarms").open("rb") as stream:
            result = execute([exe, *(root/k for k in d.plan.PINS), *paths, CUTS],
                             stdin=stream, stdout=-1)
            assert result.returncode == (0 if src == forward else 1)
            values.append(json.loads(result.stdout))
    result = receipt(inputs, values[0], landings, values[1])
    check(result)
    return result


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--audit", action="store_true", help="check the saved incomplete trial")
    mode.add_argument("--cached-ranks", type=Path)
    parser.add_argument("--cross", action="store_true", help="check the fractional cuts in two ways")
    args = parser.parse_args()
    if args.audit:
        assert not args.cross
        check(json.loads(RECEIPT.read_text()))
        print("INCOMPLETE: 1533 cells unresolved. Checked the saved trial without replaying the cover.")
    else:
        with TemporaryDirectory() as tmp:
            print(json.dumps(run(Path(tmp), args.cached_ranks, args.cross), indent=2))
