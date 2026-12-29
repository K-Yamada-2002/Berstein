"""Replay the 11-rule scan and check every outstanding alarm or cut."""
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
import os
from pathlib import Path
from subprocess import PIPE, check_call, run
import sys
from tempfile import TemporaryDirectory

from build_restart import HERE, write
import eleven as old
import post


PENDING = HERE / "pending.txt"
RECEIPT = HERE / "verification.json"
RAW = "e6f0f3cbd96b8dc30930be8779a07354aa702439f889069773bbfcb76991ff4f"
HASH = "c2d1c062a141f22847240b2f5d0767cc6e3e5bc9dc7741620f9ed3f6cae56d85"


def metadata():
    rows = [tuple(map(int, line.split())) for line in PENDING.read_text().splitlines()]
    assert sha256(PENDING.read_bytes()).hexdigest() == HASH
    assert all(len(row) == 5 for row in rows)
    assert len(rows) == len(set(rows)) == 3892
    cells = {(i,z) for i,z,h,c,j in rows}
    assert len(cells) == 1533
    assert [i for i,z,h,c,j in rows if j == -1] == [1366944]
    assert [c for i,z,h,c,j in rows if j == -2] == [2,17,32,46,60,74,86]
    counts = Counter(j for i,z,h,c,j in rows)
    assert set(counts) <= set(range(-2,11))
    jobs = sum(7 if j in (5,8) else 1 for i,z,h,c,j in rows)
    assert jobs == 18028
    return dict(sha256=HASH, cells=len(cells), flags=len(rows), jobs=jobs,
                rows_by_rule={str(i):counts[i] for i in sorted(counts)})


def replay_legacy(root, args, main, forward, inputs):
    """Require the intended partial result, including the exact pending list."""
    print("Checking the original 11-rule plan, two directions and legacy replay.",file=sys.stderr)
    landing = old.opposite.audit(root, root/"alarms")
    output = execute(root, args, forward)
    with (root/"legacy.log").open("wb") as log:
        partial = execute(root, args, main, log, 1)
    assert sha256(partial).hexdigest() == RAW
    log = (root/"legacy.log").read_bytes().splitlines()
    assert log[-1] == b"unresolved atoms"
    pending = [line[5:] for line in log if line.startswith(b"fail ")]
    assert b"\n".join(pending) + b"\n" == PENDING.read_bytes()
    cells = sorted({tuple(map(int, line.split()[:2])) for line in pending})
    assert cells == [tuple(map(int, line.split()[1:])) for line in log[:-1]
                     if line.startswith(b"unresolved ")]
    trial = old.receipt(inputs, json.loads(output), landing, json.loads(partial))
    assert json.loads(json.dumps(trial)) == json.loads(old.RECEIPT.read_text())
    print("Confirmed the old partial result and all pending flags.", file=sys.stderr)


def execute(root, args, src, log=None, code=0, sanitize=False):
    exe = src.with_suffix("")
    flags = ["-fsanitize=undefined", "-fno-sanitize-recover=all"] if sanitize else []
    check_call([os.environ.get("CXX", "c++"), "-std=c++17", "-O3", *flags, src, "-o", exe])
    with (root/"alarms").open("rb") as stream:
        proc = run([exe,*args], stdin=stream, stdout=PIPE, stderr=log)
    if proc.returncode != code:
        sys.stderr.buffer.write(proc.stdout)
        raise RuntimeError(f"{exe.name} returned {proc.returncode}, expected {code}")
    return proc.stdout


def audit_input():
    record = json.loads(old.RECEIPT.read_text())
    old.check(record)
    guard = record["simplified"]
    assert guard["states"] == 87 and guard["edges"] == 217
    assert max(map(len, guard["pads"])) <= 4
    assert tuple(map(Fraction, guard["exact"])) == old.VALUE
    assert record["trial"]["strategy"]["unresolved"] == metadata()["cells"]
    return record


def receipt(stats):
    assert stats["jobs"] == 18028 and stats["remaining"] == 0
    remaining = stats["jobs"]
    for stage in stats["rounds"]:
        assert stage["tested"] == remaining
        remaining = stage["remaining"]
        assert 0 <= remaining <= stage["tested"]
    assert remaining == 0
    assert sum(row["visits"] for row in stats["rounds"]) == stats["visits"]
    assert stats["trials"] == stats["tasks"]+stats["empty"]+stats["reused"]
    assert 0 < stats["covered"] <= stats["tasks"]
    assert 0 < stats["rewind_passed"] <= stats["rewind_trials"]
    assert stats["max_back"] <= 22
    with TemporaryDirectory() as folder:
        digests = [sha256(write(Path(folder), c).read_bytes()).hexdigest() for c in (False,True)]
    return dict(legacy_raw_sha256=RAW, pending=metadata(), checker_sha256=digests,
                coverage=stats, background=post.check(), exact_bound=list(map(str,post.VALUE)),
                inner_interval=[str(post.BOUND),str(old.d.old.HIGH)])


def replay(root, cache, cross, pending_only, sanitize):
    previous = audit_input()
    inputs = old.prepare(root, cache)
    for field,value in inputs.items():
        assert json.loads(json.dumps(value)) == previous["trial"][field]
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
    print("Checking all pending alarms and cuts.", file=sys.stderr)
    out = execute(root,[*args,PENDING],write(root,cross),sanitize=sanitize)
    record = receipt(json.loads(out))
    digest = sha256(json.dumps(record,indent=2).encode()+b"\n").hexdigest()
    print("Checked supplement, record SHA-256",digest,file=sys.stderr)
    if pending_only:
        print("Using the saved 11-rule trial. Only the supplement is being replayed.", file=sys.stderr)
    else:
        replay_legacy(root,args,main,forward,inputs)
    return record


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--audit",action="store_true")
    mode.add_argument("--cached-ranks",type=Path)
    parser.add_argument("--cross",action="store_true")
    parser.add_argument("--pending-only",action="store_true")
    parser.add_argument("--sanitize",action="store_true")
    opt = parser.parse_args()
    if opt.audit:
        assert not opt.cross and not opt.pending_only and not opt.sanitize
        audit_input()
        saved = json.loads(RECEIPT.read_text())
        assert saved == json.loads(json.dumps(receipt(saved["coverage"])))
        print("Checked the saved records, sources and guards without replaying the cover.")
    else:
        with TemporaryDirectory() as folder:
            data = replay(Path(folder),opt.cached_ranks,opt.cross,opt.pending_only,opt.sanitize)
            print(json.dumps(data,indent=2))
