"""Verify the bridge from the small-gap census to the previous global net."""
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
NET = HERE.parent / "2026-12-09-target-gap-width"


def decimal(n):
    return f"{n//10**15}.{n%10**15:015d}"


def replay():
    # Independent small shards, one at a time, retaining only one TSV.
    for name, src in (("find", "point-net.cpp"), ("audit", "audit-net.cpp")):
        subprocess.run([os.environ.get("CXX", "c++"), "-O3", "-std=c++17",
                        NET/src, "-o", name], check=True)
    lo, hi = 4080630990000000, 4100000010000000
    mesh = 5000000
    assert (hi-lo) % mesh == 0
    results = []
    start = lo
    while start < hi:
        n = min(100000, (hi-start)//mesh)
        end = start+n*mesh
        args = [decimal(start), decimal(end), str(n)]
        with open("one.tsv", "w") as f:
            run = subprocess.run(["./find", *args, str(n*30), "28"], check=True,
                                 stdout=f, stderr=subprocess.PIPE, text=True)
        rows = Path("one.tsv").read_bytes()
        assert rows.count(b"\n") == n, (start, end, run.stderr)
        audit = subprocess.check_output(["./audit", "one.tsv", *args], text=True)
        assert audit.startswith(f"independent-dyadic filled {n} bins")
        results.append(dict(start=args[0], end=args[1], bins=n, sha256=sha256(rows).hexdigest()))
        start = end
    assert start == hi
    return dict(mesh=decimal(mesh), points=sum(x["bins"] for x in results), shards=results)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with tempfile.TemporaryDirectory() as d:
        os.chdir(d)
        print(json.dumps(replay(), indent=2))
