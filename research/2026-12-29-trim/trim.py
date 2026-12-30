"""Check or replay the six complete passes of the unfinished eleven-rule test."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import cuts
from build_trim import HERE, restart, write
from scan import audit, pins, replay

SUMMARY = HERE/"prefix.json"
CHECKER = "aafa7559b8b22cc413999548eb8887f8f58dc541d24fe818cb97685bac9eef0a"
DIGEST = "a80d902f97c6eccf21d39584f043cd2c58554dc4e22dc068aa28e67041929361"


def summarize(raw,log):
    if raw.endswith(b","):
        data = json.loads(raw[:-1]+b"]}")
    else:
        data = json.loads(raw)
        assert data["remaining"]==184
    assert data["jobs"]==18095 and len(data["rounds"])==6
    rows = [list(map(int,w.split()[1:5])) for w in log.splitlines()
            if w.startswith(b"defer ") and int(w.split()[1])<6]
    payload = "".join("defer "+" ".join(map(str,r))+"\n" for r in rows).encode("ascii")
    assert len(rows)==16257 and sha256(payload).hexdigest()==DIGEST
    prev = data["jobs"]
    for j,s in enumerate(data["rounds"]):
        assert prev==s["tested"]
        prev = sum(r[0]==j for r in rows)
        assert prev==s["remaining"]
    assert prev==184
    return dict(status="INCOMPLETE",source=CHECKER,deferrals=DIGEST,
                rounds=data["rounds"],pending=[r[1:3] for r in rows if r[0]==5])


def saved(root):
    restart.audit_input()
    (root/"holes").write_bytes(cuts.edited())
    pending = root/"pending"
    info = audit(root/"holes",pending)
    record = json.loads(SUMMARY.read_text())
    assert record["status"]=="INCOMPLETE"
    assert record["deferrals"]==DIGEST
    assert sha256(write(root,pending).read_bytes()).hexdigest()==record["source"]==CHECKER
    n = info["pending"]["jobs"]
    for s in record["rounds"]:
        assert s["tested"]==n and 0<s["remaining"]<=n
        n = s["remaining"]
    assert len(record["rounds"])==6
    rows = [list(map(int,x.split())) for x in pending.read_bytes().splitlines()]
    assert len(record["pending"])==n==184
    assert record["pending"]==[list(p) for p in sorted(set(map(tuple,record["pending"])))]
    for line,v in record["pending"]:
        assert 1<=line<=len(rows)
        assert 1<=v<=7 if rows[line-1][-1] in (5,8) else v==0
    return pending,record


def check(root,cache,legacy):
    pending,record = saved(root)
    old,args,main,forward = pins(root,cache,True)
    if legacy:
        replay(root,old,args,main,forward)
    src = write(root,pending)
    start = "int first=0,last=int(passes.size());"
    text = src.read_text()
    assert text.count(start)==1
    src.write_text(text.replace(start,"int first=0,last=6;"))
    with (root/"steps").open("wb") as log:
        raw = restart.execute(root,[*args,pending],src,log,1)
    steps = (root/"steps").read_bytes()
    assert steps.endswith(b"unresolved restarts\n")
    assert summarize(raw,steps)==record


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    p = argparse.ArgumentParser(description=__doc__)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--audit",action="store_true")
    mode.add_argument("--cached-ranks",type=Path)
    p.add_argument("--legacy",action="store_true")
    opt = p.parse_args()
    with TemporaryDirectory() as folder:
        if opt.audit:
            assert not opt.legacy
            saved(Path(folder))
            print("Verified saved data and source only. After pass 5 there were 184 open tests.")
        else:
            check(Path(folder),opt.cached_ranks,opt.legacy)
            print("Matched six passes with 184 open tests.")
