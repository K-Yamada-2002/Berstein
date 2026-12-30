"""Reproduce the reserved ordinary scan and all remaining eleven-rule responses."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import handoff
import extend
import ordinary
from ordinary import HERE, restart, scan

EDITS = HERE/"edits.txt"
SAVED = HERE/"verification.json"


def additional(initial,holes,pending,cache=None):
    target = json.loads((HERE/"partition.json").read_bytes())
    if cache is not None:
        assert handoff.entry(cache)==target["entry"]
    assert handoff.endpoint()==target["endpoint"]
    key = handoff.check_change(handoff.readlist(initial.read_bytes()),
                               handoff.tagged(ordinary.cuts.edited()),
                               holes.read_bytes(),pending.read_bytes())
    assert key==target["sorted_input"]


def stages(stats,log,pending):
    items = []
    for n,row in enumerate(extend.rows(pending.read_bytes()),1):
        items.extend((n,v) for v in (range(1,8) if row[-1] in (5,8) else [0]))
    assert len(items)==stats["jobs"]
    records = [tuple(map(int,row.split()[1:5])) for row in log if row.startswith(b"defer ")]
    lines = [tuple(map(int,row.split()[2:6:3])) for row in log if row.startswith(b"end pass ")]
    assert lines==[(j,r["remaining"]) for j,r in enumerate(stats["rounds"])]
    assert all(0<=j<len(lines) and cost>=0 for j,i,v,cost in records)
    pos = 0
    for j,r in enumerate(stats["rounds"]):
        assert r["tested"]==len(items)>0
        assert 0<=r["remaining"]<=len(items)
        batch = records[pos:pos+r["remaining"]]
        assert all(p==j for p,i,v,cost in batch)
        subset = [(i,v) for p,i,v,cost in batch]
        chosen = set(subset)
        assert subset==[x for x in items if x in chosen]
        items = subset
        pos += len(items)
    assert pos==len(records) and len(items)==stats["remaining"]
    packed = b"".join(("defer %d %d %d %d\n"%r).encode("ascii") for r in records)
    return dict(count=len(records),sha256=sha256(packed).hexdigest())


def info(root,pending,baseline,selected,stats,trace):
    assert len(stats["rounds"])<=8 and len(stats["rounds"])>0
    todo = stats["jobs"]
    assert todo==selected["jobs"][2]
    assert 0<=todo-baseline["pending"]["jobs"]<=selected["edits"]
    for j,s in enumerate(stats["rounds"]):
        assert s["mesh"]==(16 if j<4 else 32)
        assert s["tested"]==todo>0 and 0<=s["remaining"]<=todo
        todo=s["remaining"]
    assert todo==stats["remaining"]==0
    assert sum(v["visits"] for v in stats["rounds"])==stats["visits"]
    assert sum(v["remaining"] for v in stats["rounds"])==trace["count"]
    assert len(trace["sha256"])==64
    assert stats["trials"]==stats["tasks"]+stats["empty"]+stats["reused"]
    assert 0<stats["covered"]<=stats["tasks"]
    assert 0<stats["rewind_passed"]<=stats["rewind_trials"]
    assert 0<stats["center_covers"]<=stats["center_tests"]
    assert 0<=stats["retry_covers"]<=stats["retries"]
    assert stats["max_back"]<=22
    checkers = []
    for cross in (False,True):
        path = extend.write(root,pending,selected["histories"]["exclusions"],cross)
        checkers.append(ordinary.digest(path))
    previous = restart.audit_input()
    old = scan.old
    assert previous["trial"]["entry"][0]["cell"]==62405
    return dict(ordinary_sha256=ordinary.digest(ordinary.SCAN),
                alarms_sha256=previous["trial"]["plan"]["sha256"],
                input_sha256=previous["trial"]["inputs"],
                modifications=selected,checkers=checkers,ordered_deferrals=trace,
                coverage=stats,entry=previous["trial"]["entry"],
                noncentral=previous["simplified"],exact_bound=list(map(str,old.VALUE)),
                inner_interval=[str(old.BOUND),str(old.d.old.HIGH)])


def collected(root,raw,log,baseline,initial):
    _,pending,selected = extend.prepare(root,EDITS,initial)
    stats = json.loads(raw)
    return info(root,pending,baseline,selected,stats,stages(stats,log,pending))


def audit(root):
    baseline,initial = ordinary.audit(root)
    holes,pending,selected = extend.prepare(root,EDITS,initial)
    additional(initial,holes,pending)
    saved = json.loads(SAVED.read_text())
    record = info(root,pending,baseline,selected,saved["coverage"],saved["ordered_deferrals"])
    assert saved==json.loads(json.dumps(record))


def check(root,opt):
    args,baseline,initial = ordinary.run(root,opt.cached_ranks,opt.legacy)
    holes,pending,selected = extend.prepare(root,EDITS,initial)
    additional(initial,holes,pending,root)
    src = extend.write(root,pending,selected["histories"]["exclusions"],opt.cross)
    print("Testing",selected["jobs"][2],"alarms and cuts with histories.",file=sys.stderr)
    with (root/"details.log").open("wb") as log:
        raw = restart.execute(root,[*args,holes,pending],src,log,sanitize=opt.sanitize)
    lines = (root/"details.log").read_bytes().splitlines()
    record = collected(root,raw,lines,baseline,initial)
    if opt.compare:
        assert json.loads(json.dumps(record))==json.loads(SAVED.read_text())
    return record


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--audit",action="store_true")
    modes.add_argument("--cached-ranks",type=Path)
    parser.add_argument("--legacy",action="store_true")
    parser.add_argument("--cross",action="store_true")
    parser.add_argument("--sanitize",action="store_true")
    parser.add_argument("--compare",action="store_true")
    opt = parser.parse_args()
    with TemporaryDirectory() as folder:
        if opt.audit:
            assert not (opt.legacy or opt.cross or opt.sanitize or opt.compare)
            audit(Path(folder))
            print("Checked the saved records, sources, noncentral bounds and all changed obligations.")
        else:
            result = check(Path(folder),opt)
            print(json.dumps(result,indent=2))
