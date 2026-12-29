"""Prepare and audit a four-pass first scan. Never asserts interval coverage."""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

import pair_plan
import pair_inverse as independent
import build_pair
import pair_guard
from build_rescue import HERE, sizes
import cuts
from scan import history, open_list, restart

old = restart.old
D = pair_plan.d
PLAN = D.plan
LOW = pair_guard.LOW
HIGH = D.old.HIGH
SAVED,PENDING = HERE/"scan.json",HERE/"pending.txt"


def inputs(root,cache):
    table = json.loads((PLAN.OLD/"branch/verification.json").read_bytes())
    ranks = json.loads((PLAN.OLD/"independent-2026-12-25/four-recomputed.json").read_bytes())
    assert ranks["early"]==PLAN.PINS["lowres"]
    assert ranks["source"]==table["sha256"]==PLAN.PINS["bres"]
    base = D.old.pitch.replay
    if cache is None:
        assert base.replay(root,early=True)==table
    else:
        for f in ("bres","lowres"):
            copyfile(cache/f,root/f)
    cfg,_,bind,_,_ = base.base.data(root)
    assert cfg["roots"][0]==["111111","1231"]
    assert bind.side("111111")[0]==1 and bind.side("1231")[0]==32
    entry = bind.chain(cfg["roots"][:1],LOW,HIGH)
    assert entry==table["entry"]==ranks["entry"]
    plan = pair_plan.plan(root,root/"alarms")
    return dict(pins=PLAN.PINS,entry=entry,test=[str(LOW),str(HIGH)],plan=plan)


def arguments(root):
    args = [root/k for k in PLAN.PINS]
    for i,data in enumerate(old.n.headers()):
        p = root/f"p{i}"
        p.write_bytes(data)
        args.append(p)
    assert len(args)==11
    p = root/"holes"
    p.write_bytes(cuts.edited())
    return args+[p]


def hashes():
    result = []
    for cross in (False,True):
        main,forward = build_pair.sources(cross)
        result.append([sha256(t.encode()).hexdigest() for t in (build_pair.first_four(main),forward)])
    return result


def pending_summary(pending):
    count,cells,tests = sizes(pending)
    kinds = Counter(int(row.split()[-1]) for row in pending.read_bytes().splitlines())
    return dict(sha256=PLAN.filehash(pending),flags=count,cells=cells,jobs=tests,
                counts={str(i):kinds[i] for i in sorted(kinds)})


def audit(info,pending,holes):
    assert holes.read_bytes()==cuts.edited()
    assert info["histories"]==history(holes)
    assert info["histories"]["sha256"]=="a49bb5b65a7378456098c30ee74fc1357c16f7f721a01a76b22d8139a98defda"
    assert info["pending"]==pending_summary(pending)
    assert info["background"]==pair_guard.guard()
    assert info["sources"]==hashes()
    t = info["inputs"]
    assert t["pins"]==PLAN.PINS
    assert t["entry"]==json.loads((PLAN.OLD/"branch/verification.json").read_bytes())["entry"]
    entry, = t["entry"]
    assert entry["cell"]==62405 and entry["bin"]==-26 and entry["run"]==[22,199]
    a,b = map(F,entry["guaranteed"])
    assert a < LOW < pair_guard.BOUND < HIGH < b
    assert t["test"]==[str(LOW),str(HIGH)]
    plan,other = t["plan"],info["landings"]
    assert plan["sha256"]=="174e2a0613bf1db9c251aceb6d79f7df7167b9465bd124ab89602144e3a5ad23"
    assert plan["flags"]==other["marks"]==1829241
    assert plan["combinations"]==other["width_combinations"]==451
    assert plan["deleted"]==80
    total = [sum(v) for v in plan["per_prefix"]]
    assert total==[661954,661954,505253] and sum(total)+plan["deleted"]==plan["flags"]
    assert other["required"]==sum(other["counts"])==1821747
    assert len(other["counts"])==3 and all(a<=b for a,b in zip(other["counts"],total))
    assert info["forward"]==dict(states=117,contexts=203,hands=2523073,conditions=97,tests=244738081)
    partial = info["partial"]
    assert partial["flags"]==plan["flags"] and partial["histories"]==5772
    assert len(partial["passes"])==4
    left,kept = partial["cells"],0
    for stage in partial["passes"]:
        assert stage["retained"]==kept and 0<=stage["success"]<=stage["tested"]
        kept += stage["success"]
        left -= stage.get("verified_count",len(stage.get("verified",[])))
        assert left==stage["remaining"]
    assert left==partial["unresolved"]==info["pending"]["cells"]


def receipt(data,other,forward,raw,log,holes,pending):
    pending.write_bytes(open_list(log))
    record = PLAN.four.compact({"strategy":json.loads(raw)})["strategy"]
    info = dict(inputs=data,landings=other,forward=forward,raw_sha256=sha256(raw).hexdigest(),
                histories=history(holes),partial=record,pending=pending_summary(pending),
                background=pair_guard.guard(),sources=hashes())
    audit(info,pending,holes)
    return info


def prepare(root,cache):
    data = inputs(root,cache)
    args = arguments(root)
    assert PLAN.filehash(root/"alarms")==data["plan"]["sha256"]
    for k,v in PLAN.PINS.items():
        assert PLAN.filehash(root/k)==v
    return data,args


def replay(root,data,args,cross):
    other = independent.audit(root,root/"alarms")
    main,forward = build_pair.write(root,cross)
    f = json.loads(restart.execute(root,args,forward))
    with (root/"c.log").open("wb") as log:
        raw = restart.execute(root,args,main,log,1)
    log = (root/"c.log").read_bytes().splitlines()
    return receipt(data,other,f,raw,log,args[-1],root/"pending")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--audit",action="store_true")
    mode.add_argument("--cached-ranks",type=Path)
    parser.add_argument("--cross",action="store_true")
    opt = parser.parse_args()
    with TemporaryDirectory() as folder:
        target = Path(folder)
        if opt.audit:
            assert not opt.cross
            audit(json.loads(SAVED.read_bytes()),PENDING,arguments(target)[-1])
            print("Initial scan only. Checked inputs and records without replaying the cover.")
        else:
            result = replay(target,*prepare(target,opt.cached_ranks),opt.cross)
            assert (target/"pending").read_bytes()==PENDING.read_bytes()
            assert result==json.loads(SAVED.read_bytes())
            print(json.dumps(result,indent=2))
