"""Reconstruct the completed passes of the strict two-core test."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import first
from build_rescue import HERE, sub, write

SAVED = HERE/"prefix.json"
SOURCE = "1786a9ce9c5b1259a1678ab8f3363212585ca557acc7679c016f32f964822c62"


def variants(path):
    for i,row in enumerate(path.read_bytes().splitlines(),1):
        j = int(row.split()[-1])
        for k in (range(1,8) if j==0 else [0]):
            yield i,k


def summarize(raw,log,pending=first.PENDING):
    if raw.endswith(b","):
        # Only completed passes have a JSON object.
        record = json.loads(raw[:-1]+b"]}")
    else:
        record = json.loads(raw)
        assert record["remaining"]==record["rounds"][-1]["remaining"]
    steps = record["rounds"]
    remain = list(variants(pending))
    assert len(remain)==record["jobs"]==31809 and 1<=len(steps)<=8
    lines = [w.split() for w in log.splitlines() if w.startswith(b"defer ")]
    endings = [w.split() for w in log.splitlines() if w.startswith(b"end pass ")]
    assert len(endings)==len(steps)
    digest = sha256()
    for j,s in enumerate(steps):
        assert len(remain)==s["tested"]
        rows = [list(map(int,w[1:5])) for w in lines if int(w[1])==j]
        for row in rows:
            assert len(row)==4 and row[3]>=0
            digest.update(("defer "+" ".join(map(str,row))+"\n").encode())
        left = [(i,k) for _,i,k,cost in rows]
        kept = set(left)
        assert left==[t for t in remain if t in kept]
        assert len(left)==s["remaining"]>0
        assert list(map(int,endings[j][2:4]+endings[j][5:6]))==[j,len(remain),len(left)]
        remain = left
    return dict(status="INCOMPLETE",source=SOURCE,deferrals=digest.hexdigest(),
                rounds=steps,pending=list(map(list,remain)))


def saved(root):
    scan = json.loads(first.SAVED.read_bytes())
    first.audit(scan,first.PENDING,first.arguments(root)[-1])
    record = json.loads(SAVED.read_bytes())
    assert record["status"]=="INCOMPLETE"
    exe = write(root,first.PENDING)
    assert first.PLAN.filehash(exe)==record["source"]==SOURCE
    seq = list(variants(first.PENDING))
    n = len(seq)
    assert n==scan["pending"]["jobs"]
    for s in record["rounds"]:
        assert s["tested"]==n and 0<s["remaining"]<=n and s["visits"]>=0
        n = s["remaining"]
    kept = set(map(tuple,record["pending"]))
    assert len(kept)==n
    assert record["pending"]==[list(t) for t in seq if t in kept]
    return scan,record,exe


def check(root,cache,full):
    scan,record,exe = saved(root)
    data,args = first.prepare(root,cache)
    assert data==scan["inputs"]
    if full:
        assert first.replay(root,data,args,True)==scan
        assert (root/"pending").read_bytes()==first.PENDING.read_bytes()
    passes = len(record["rounds"])
    exe.write_text(sub(exe.read_text(),"int first=0,last=int(passes.size());",
                       f"int first=0,last={passes};"))
    with (root/"progress").open("wb") as log:
        output = first.restart.execute(root,[*args,first.PENDING],exe,log,1)
    trace = (root/"progress").read_bytes()
    assert trace.endswith(b"unresolved restarts\n")
    assert summarize(output,trace)==record
    return record


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--audit",action="store_true")
    mode.add_argument("--cached-ranks",type=Path)
    parser.add_argument("--full",action="store_true")
    opt = parser.parse_args()
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        if opt.audit:
            assert not opt.full
            record = saved(root)[1]
            print("Checked inputs and recorded progress without replaying the search.")
        else:
            record = check(root,opt.cached_ranks,opt.full)
        print(record["status"],len(record["rounds"]),"passes,",len(record["pending"]),"open tests.")
