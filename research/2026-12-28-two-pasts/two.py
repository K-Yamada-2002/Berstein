"""Rebuild the guard, the joint prefix audit, the marks and the closed cover."""
import argparse
from collections import Counter
from fractions import Fraction as F
import json
import os
from pathlib import Path
from subprocess import check_call, check_output
import sys
from tempfile import TemporaryDirectory

import generate
HERE, PREV = generate.HERE, generate.BASE
sys.path.insert(0, str(PREV))
import shift
from shift import guard, literal, audit, three, plan, old

LONG = HERE / "long.txt"
RECEIPT = HERE / "verification.json"
LOW, BOUND = F("4.31177430"), F("4.311774303383078314")
A, B, D = 336660299155, 1894052, 78077906205
STRENGTHENED = shift.STRENGTHENED + (((6,), "12132", shift.CORE, ""),)
LITERALS = shift.LITERALS + ("31212132" + shift.CORE,)


def histories():
    head, *lines = LONG.read_text(encoding="ascii").splitlines()
    assert head == "6 1213"
    assert STRENGTHENED[7] == ((6,), "1213" + three.RULES[5][1], shift.CORE, "")
    cells = [tuple(map(int,line.split())) for line in lines]
    assert cells == sorted(set(cells)) and len(cells)==76
    counts = Counter()
    for row, z, side, n in cells:
        assert 0 <= row < 42*42*2*419 and row!=62405 and 0<=z<208
        assert side in (0,1) and n in (2,3,4)
        counts[str(n)]+=1
    assert counts == {"2":2,"3":16,"4":58}
    return [shift.histories(),dict(sha256=plan.filehash(LONG),start=6,path="1213",
                                   lengths=dict(sorted(counts.items())))]


def bounds():
    cap = guard.guard(STRENGTHENED)
    words = literal.audit(LITERALS,STRENGTHENED)
    lo,hi = audit.endpoints(A,B,D)
    assert cap["exact"] == [str(F(A,D)),str(F(-B,D))]
    assert cap["left"] == ["1211231123","1323"]
    assert cap["right"] == ["1123121311331","3231"]
    assert LOW < BOUND-F(1,10**18) < F(cap["lower"]) < lo < hi < F(cap["upper"]) < BOUND
    assert max(map(len,cap["pads"])) <= 4
    cert = words["bound"]
    assert F(cert["fixed_upper"],cert["denominator"]) < lo
    assert hi < F(cert["arm_upper"],cert["denominator"]) < BOUND
    a,b = audit.endpoints(shift.A,shift.B,shift.D)
    assert F("0.00000027592453102356080") < a-hi < b-lo < F("0.00000027592453102356081")
    return cap,json.loads(json.dumps(words))


def receipt(inputs, forward, landings, raw):
    data = dict(inputs)
    data["guard"], words = bounds()
    return dict(proof=old.report(data,raw),literal=words,
                histories=histories(),forward=forward,landings=landings)


def check(result):
    generate.source()
    prev = json.loads(shift.RECEIPT.read_text())
    proof = result["proof"]
    assert proof["inputs"] == prev["proof"]["inputs"] == plan.PINS
    assert proof["entry"] == prev["proof"]["entry"]
    assert proof["entry_test"] == [str(LOW),str(old.HIGH)]
    entry, = proof["entry"]
    start,stop = map(F,entry["guaranteed"])
    assert start < LOW < BOUND < old.HIGH < stop and entry["cell"]==62405
    cap,words = bounds()
    assert cap==proof["guard"] and words==result["literal"]
    assert histories()==result["histories"]
    assert result["forward"]==dict(states=61,contexts=106,hands=1309053,tests=39271590)
    marks = proof["plan"]
    assert marks==prev["proof"]["plan"]
    alt = result["landings"]
    assert alt==prev["landings"]
    assert len(alt["counts"])==len(marks["counts"])==6
    assert all(a<=b for a,b in zip(alt["counts"],marks["counts"]))
    assert alt["required"]==sum(alt["counts"])
    s = proof["strategy"]
    assert s["flags"]==marks["flags"]==alt["marks"]==392538 and s["histories"]==146
    rest, saved = s["cells"], 0
    assert 0 < rest <= s["refused"]+146
    for stage in s["passes"]:
        assert stage["retained"]==saved and stage["success"]<=stage["tested"]
        saved+=stage["success"]
        rest-=stage.get("verified_count",len(stage.get("verified",[])))
        assert rest==stage["remaining"]
    assert s["unresolved"]==rest==0


def run(root,cache):
    inputs = old.prepare(root,cache,low=LOW,rules=three.RULES,deleted=three.DELETE)
    main = root/"main.cpp"
    main.write_text(generate.source())
    results = []
    for src in (HERE/"forward.cpp",main):
        exe=root/src.stem
        check_call([os.environ.get("CXX","c++"),"-std=c++17","-O3",
                    "-I",HERE,"-I",root,src,"-o",exe])
        with (root/"alarms").open("rb") as fp:
            results.append(json.loads(check_output(
                [exe,*(root/k for k in plan.PINS),shift.MASK,LONG],stdin=fp)))
    out = receipt(inputs,results[0],shift.landing_audit(root),results[1])
    check(out)
    return out


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--audit",action="store_true",help="receipt and heights only")
    mode.add_argument("--cached-ranks",type=Path)
    args=parser.parse_args()
    if args.audit:
        check(json.loads(RECEIPT.read_text()))
        print("Heights, overlap and receipt agree. The cover was not rerun.")
    else:
        with TemporaryDirectory() as tmp:
            print(json.dumps(run(Path(tmp),args.cached_ranks),indent=2))
