"""Check all ordinary donations against the whole reserved area."""
from hashlib import sha256
import json
from pathlib import Path
import sys

import handoff
import reserve
from reserve import HERE, scan
from build_trim import restart
import cuts

SCAN = HERE/"scan.json"
CELLS = "0929d6eb5eee4888c6b7c998a316ae1e15b1d47c6a5cbc31648cbd8453315597"
MAIN = "4c79d0a40c0a3cd094e3e4abeda3536e806b9ed4cef653b72538e9511440ad39"
FORWARD = "96a95c36e1ed4ef48c895642be2d1ec7c83de35fd7dff6532d88d8cb2eb5b985"


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def sources(root):
    cells = reserve.entries()
    assert len(cells)==265 and digest(reserve.RESERVED)==CELLS
    assert all(16 not in divmod(i//838,42) for i,z in cells)
    main,fwd = reserve.write(root,cells)
    assert digest(main)==MAIN and digest(fwd)==FORWARD
    return main,fwd


def receipt(raw,lines,path,pending):
    assert path.read_bytes()==cuts.edited()
    result = scan.receipt(raw,lines,path,pending)
    assert lines[-3].startswith(b"cross ") and lines[-2].startswith(b"reserved ")
    counters = lambda row: list(map(int,row.split()[1:]))
    result.update(reserved_sha256=CELLS,main_sha256=MAIN,forward_sha256=FORWARD,
                  cross=counters(lines[-3]),reserved=counters(lines[-2]))
    check(result,path,pending)
    return result


def check(data,path,pending):
    assert data["reserved_sha256"]==CELLS
    assert data["main_sha256"]==MAIN and data["forward_sha256"]==FORWARD
    assert len(data["cross"])==4 and min(data["cross"])>0
    assert len(data["reserved"])==3 and data["reserved"][0]==265 and min(data["reserved"])>0
    assert path.read_bytes()==cuts.edited()
    assert data["histories"]==scan.history(path)
    assert data["histories"]["sha256"]=="a49bb5b65a7378456098c30ee74fc1357c16f7f721a01a76b22d8139a98defda"
    assert data["pending"]==scan.summary(pending)
    info = data["partial"]
    assert info["flags"]==2512758 and info["histories"]==5772
    assert info["cells"]<=info["refused"]+info["histories"]
    previous,kept = info["cells"],0
    stages = [(16,8,6,0),(16,12,6,0),(16,12,5,0),(16,12,5,1),
              (16,12,4,0),(32,14,4,1),(64,16,4,1)]
    assert len(info["passes"])==len(stages)
    for p,q in zip(info["passes"],stages):
        assert tuple(p[k] for k in ("resolution","depth","cutoff","local"))==q
        assert p["retained"]==kept and 0<=p["success"]<=p["tested"]
        kept += p["success"]
        previous -= p.get("verified_count",len(p.get("verified",[])))
        assert p["remaining"]==previous
    assert previous==info["unresolved"]==data["pending"]["cells"]>0


def audit(root):
    record = json.loads(SCAN.read_text())
    sources(root)
    path,pending = root/"holes",root/"pending"
    path.write_bytes(cuts.edited())
    pending.write_bytes(scan.rebuild(record["pending"]["changes_from_restart"]))
    check(record,path,pending)
    return record,pending


def run(root,cache,legacy):
    saved,args,_,_ = scan.pins(root,cache,True)
    main,forward = sources(root)
    if legacy:
        assert scan.old.opposite.audit(root,root/"alarms")==saved["landings"]
        assert json.loads(restart.execute(root,args,forward))==saved["forward"]
        with (root/"initial.log").open("wb") as log:
            raw = restart.execute(root,args,main,log,1)
        lines = (root/"initial.log").read_bytes().splitlines()
        record = receipt(raw,lines,args[-1],root/"pending")
        assert record==json.loads(SCAN.read_text())
        p,_,checks = handoff.check_ordinary(raw,lines,args[-1].read_bytes(),root/"alarms")
        assert p==handoff.readlist((root/"pending").read_bytes())
        assert checks==json.loads((HERE/"partition.json").read_bytes())["partition"]
    else:
        print("Reusing the saved ordinary scan and the forward and landing checks.",file=sys.stderr)
    cert,pending = audit(root)
    return args[:-1],cert,pending


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    root = Path(sys.argv[1])
    assert digest(root/"reserved.cpp")==MAIN and digest(root/"forward.cpp")==FORWARD
    log = (root/"c.log").read_bytes().splitlines()
    data = receipt((root/"c.raw").read_bytes(),log,Path(sys.argv[2]),root/"pending")
    print(json.dumps(data,indent=2))
