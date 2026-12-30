"""Check the initial scan, including diagnostics for its remaining tests."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys
from types import FunctionType

import cuts
from build_trim import Full, HERE, restart, sizes

old = Full.old
SCAN = HERE/"scan.json"


def history(path):
    # Do not change the path constant in the original module.
    fn = old.history
    return FunctionType(fn.__code__,dict(fn.__globals__,CUTS=path))()


def pins(root, cache, cross):
    saved = restart.audit_input()
    inputs = old.prepare(root,cache)
    assert all(json.loads(json.dumps(v)) == saved["trial"][k] for k,v in inputs.items())
    for k,v in old.d.plan.PINS.items():
        assert old.d.plan.filehash(root/k)==v
    assert old.d.plan.filehash(root/"alarms")==saved["trial"]["plan"]["sha256"]
    main,forward = old.write(root,cross)
    heads = list(old.n.headers())
    paths = [root/f"p{j}" for j in range(len(heads))]
    assert len(paths)==7 and [path.read_bytes() for path in paths]==heads
    path = root/"holes"
    path.write_bytes(cuts.edited())
    args = [*(root/k for k in old.d.plan.PINS),*paths,path]
    return saved,args,main,forward


def open_list(log):
    assert log[-1]==b"unresolved atoms"
    failed = [line[5:] for line in log if line.startswith(b"fail ")]
    rows = [tuple(map(int,row.split())) for row in failed]
    assert len(set(rows))==len(rows) and all(len(row)==5 for row in rows)
    assert [r[:2] for r in rows]==sorted(r[:2] for r in rows)
    cells = [tuple(map(int,line.split()[1:])) for line in log[:-1] if line.startswith(b"unresolved ")]
    assert sorted({r[:2] for r in rows})==cells
    return b"\n".join(failed)+b"\n"


def groups(data):
    result = {}
    for line in data.decode("ascii").splitlines():
        i,z,*rest = map(int,line.split())
        result.setdefault((i,z),[]).append(rest)
    return result


def diff(data):
    a,b = groups(restart.PENDING.read_bytes()),groups(data)
    return [[*k,*b.get(k,[])] for k in sorted(set(a)|set(b)) if a.get(k)!=b.get(k)]


def rebuild(delta):
    rows = groups(restart.PENDING.read_bytes())
    for i,z,*values in delta:
        rows[i,z] = values
    return "".join(" ".join(map(str,(*k,*v)))+"\n" for k in sorted(rows) for v in rows[k]).encode("ascii")


def summary(pending):
    entries = [row.split() for row in pending.read_text().splitlines()]
    n,cells,length = sizes(pending)
    counts = Counter(int(row[-1]) for row in entries)
    assert set(counts)<=set(range(-2,11))
    data = pending.read_bytes()
    delta = diff(data)
    assert rebuild(delta)==data
    return dict(sha256=sha256(data).hexdigest(),cells=cells,flags=n,jobs=length,
                rows_by_rule={str(i):counts[i] for i in sorted(counts)},changes_from_restart=delta)


def receipt(raw,log,path,pending):
    pending.write_bytes(open_list(log))
    record = old.d.plan.four.compact({"strategy":json.loads(raw)})
    return dict(raw_sha256=sha256(raw).hexdigest(),histories=history(path),
                partial=record["strategy"],pending=summary(pending))


def replay(root,saved,args,main,forward):
    assert old.opposite.audit(root,root/"alarms")==saved["landings"]
    assert json.loads(restart.execute(root,args,forward))==saved["forward"]
    with (root/"initial.log").open("wb") as log:
        raw = restart.execute(root,args,main,log,1)
    lines = (root/"initial.log").read_bytes().splitlines()
    result = receipt(raw,lines,args[-1],root/"pending")
    assert result==json.loads(SCAN.read_text())
    return result


def audit(path,pending):
    res = json.loads(SCAN.read_text())
    assert path.read_bytes()==cuts.edited()
    assert res["histories"]==history(path)
    assert res["histories"]["sha256"]=="a49bb5b65a7378456098c30ee74fc1357c16f7f721a01a76b22d8139a98defda"
    pending.write_bytes(rebuild(res["pending"]["changes_from_restart"]))
    assert res["pending"]==summary(pending)
    p = res["partial"]
    assert p["histories"]==res["histories"]["exclusions"]==5772
    assert p["flags"]==2512758 and p["refused"]==21832 and p["cells"]==13646
    cells,kept = p["cells"],0
    for phase in p["passes"]:
        assert phase["retained"]==kept
        assert 0 <= phase["success"] <= phase["tested"]
        kept += phase["success"]
        cells -= phase.get("verified_count",len(phase.get("verified",[])))
        assert phase["remaining"]==cells
    assert cells==p["unresolved"]==res["pending"]["cells"]
    return res


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    root = Path(sys.argv[1])
    assert (root/"holes").read_bytes()==cuts.edited()
    raw = (root/"c.raw").read_bytes()
    messages = (root/"c.log").read_bytes().splitlines()
    print(json.dumps(receipt(raw,messages,root/"holes",root/"pending"),indent=2))
