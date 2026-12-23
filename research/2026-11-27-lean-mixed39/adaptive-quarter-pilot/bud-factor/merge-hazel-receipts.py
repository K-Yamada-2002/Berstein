"""Accumulate row ids from completed local checked runs.

Receipts record executions; this does NOT prove that somebody else's
receipt is true. Use only trusted records of actual Lean runs. It checks
the fixed chart/mask hashes, requested ids, trace, checker build manifest
and exact success output. The resulting sorted id file is a resume
index, not by itself a verified spectrum interval.

Usage: merge-hazel-receipts.py prior.ids[.xz] out.ids[.xz] receipt-dir...
"""
import hashlib,json,lzma,re,sys
from pathlib import Path
ROWS="97828b0f11b1209d6d0a7ffa5136442d3b136cfb56a0014da17242367651b3f0"
CHART="8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd"
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
prior,out=map(Path,sys.argv[1:3])
assert not out.exists()
data=lzma.decompress(prior.read_bytes()) if prior.suffix=='.xz' else prior.read_bytes()
initial=list(map(int,data.split()))
assert initial==sorted(set(initial)) and all(0<=i<1478232 for i in initial)
ids=set(initial)
for d in map(Path,sys.argv[3:]):
    r=json.loads((d/"receipt.json").read_text())
    assert r["status"]=="accepted-selected" and r["rows_sha256"]==ROWS and r["chart_sha256"]==CHART
    for field,name in [("ids_sha256","requested.ids"),("trace_sha256","trace"),
                       ("receipt_sha256","lean-receipt.txt"),
                       ("checker_build_manifest_sha256","build-inputs.sha256")]:
        assert r[field]==sha(d/name), (d,field)
    requested=list(map(int,(d/"requested.ids").read_text().split()))
    assert requested==sorted(set(requested)) and len(requested)==r["count"]
    assert requested[0]==r["first"] and requested[-1]==r["last"]
    assert all(0<=i<1478232 for i in requested)
    log=(d/"lean-receipt.txt").read_text()
    m=re.search(r"selected-cached: \{ rows := (\d+), boxes := (\d+), donors := (\d+), leaves := (\d+), splits := (\d+) \}",log)
    assert m and int(m[1])==len(requested) and int(m[2])==r["boxes"] and int(m[3])==r["donors"]
    ids.update(requested)
text="".join(f"{i}\n" for i in sorted(ids)).encode()
out.write_bytes(lzma.compress(text,preset=9) if out.suffix==".xz" else text)
print(f"{len(initial)} -> {len(ids)} distinct rows; {1478232-len(ids)} remain")
