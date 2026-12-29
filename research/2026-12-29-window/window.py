"""Check all unresolved flags of the 11-rule trial for this background."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import postwindow as guard
import restart
from build_window import write

HERE = guard.HERE
SAVED = HERE/"verification.json"


def inputs():
    data = restart.audit_input()
    assert data["trial"]["strategy"]["unresolved"] == 1533
    return data


def receipt(stats):
    remaining = stats["jobs"]
    assert remaining == 18028
    for stage in stats["rounds"]:
        assert stage["tested"] == remaining
        remaining = stage["remaining"]
        assert 0 <= remaining <= stage["tested"]
    assert remaining == stats["remaining"] == 0
    assert sum(row["visits"] for row in stats["rounds"]) == stats["visits"]
    assert stats["trials"] == stats["tasks"]+stats["empty"]+stats["reused"]
    assert 0 < stats["covered"] <= stats["tasks"]
    assert 0 < stats["rewind_passed"] <= stats["rewind_trials"]
    assert stats["max_back"] <= 22
    assert 0 < stats["center_covers"] <= stats["center_tests"]
    with TemporaryDirectory() as folder:
        digests = [sha256(write(Path(folder), c).read_bytes()).hexdigest() for c in (False,True)]
    return dict(legacy_raw_sha256=restart.RAW, pending=restart.metadata(), checker_sha256=digests,
                coverage=stats, background=guard.check(), exact_bound=list(map(str,guard.VALUE)),
                inner_interval=[str(guard.BOUND),str(guard.old.d.old.HIGH)])


def check(root, cache, cross, legacy, sanitize):
    previous = inputs()
    old = restart.old
    trial = old.prepare(root, cache)
    assert all(json.loads(json.dumps(v)) == previous["trial"][k] for k,v in trial.items())
    for name,digest in old.d.plan.PINS.items():
        assert old.d.plan.filehash(root/name) == digest
    assert old.d.plan.filehash(root/"alarms") == previous["trial"]["plan"]["sha256"]
    main,forward = old.write(root,cross)
    paths = []
    for j,data in enumerate(old.n.headers()):
        path = root/f"p{j}"
        assert path.read_bytes() == data
        paths.append(path)
    assert len(paths) == 7 and old.history() == previous["histories"]
    args = [*(root/k for k in old.d.plan.PINS), *paths, old.CUTS]
    print("Checking all 18,028 jobs in the new graph.",file=sys.stderr)
    output = restart.execute(root,[*args,restart.PENDING],write(root,cross),sanitize=sanitize)
    record = receipt(json.loads(output))
    if legacy:
        restart.replay_legacy(root,args,main,forward,trial)
    else:
        print("Using the saved 11-rule trial for the initial list.",file=sys.stderr)
    return record


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--audit",action="store_true")
    mode.add_argument("--cached-ranks",type=Path)
    parser.add_argument("--cross",action="store_true")
    parser.add_argument("--legacy",action="store_true")
    parser.add_argument("--sanitize",action="store_true")
    opt = parser.parse_args()
    if opt.audit:
        assert not opt.cross and not opt.legacy and not opt.sanitize
        inputs()
        saved = json.loads(SAVED.read_text())
        assert saved == json.loads(json.dumps(receipt(saved["coverage"])))
        print("Checked the saved records, sources and guards without replaying the cover.")
    else:
        with TemporaryDirectory() as folder:
            data = check(Path(folder),opt.cached_ranks,opt.cross,opt.legacy,opt.sanitize)
            print(json.dumps(data,indent=2))
