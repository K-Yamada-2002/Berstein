#!/usr/bin/env bash
set -euo pipefail
repo=$(realpath "$1")
out=$(realpath -m "$2")
here=$(dirname "$(realpath "$0")")
mkdir -p "$out/run"
ln -s "$repo" "$out/repo"
cp -a "$here/." "$out/run/"
cd "$out/run"
sha256sum -c SHA256SUMS >/dev/null
python3 -B decode_witnesses.py
python3 -B audit_literal.py safe-4.3-r4.json safe-4.3075-r4.json | cmp - literal-audit-v2.jsonl
python3 -B audit_envelopes.py | cmp - envelope-independent.jsonl
python3 -B sharp.py compact-safe-4.3-r4.json compact-safe-4.3075-r4.json union4300-r9.json union43075-r9.json | cmp - sharp.audit.jsonl
for d in cap430 cap43075; do python3 -B audit_roots.py "$d" | cmp - "$d/independent-audit.json"; done
python3 -B audit_graph_roots.py union4300 | cmp - union4300/audit.json
for d in union431126 union431126-sharp union4300-sharp; do python3 -B audit_graph_roots.py "$d" | cmp - "$d/audit2.json"; done
python3 -B audit_shape_support.py cap430 0 cap430/shape-0-S16.mask cap430/shape-deleted3.jsonl cap430/shape-deleted4.jsonl | cmp - cap430/shape-support.audit.json
python3 -B audit_deleted.py cap430/chart cap430/raw-deleted3.jsonl cap430/raw-deleted4.jsonl | cmp - cap430/raw-deleted.audit.jsonl
python3 -B audit_deleted.py cap430/chart cap430/shape-deleted3.jsonl cap430/shape-deleted4.jsonl | cmp - cap430/shape-deleted.audit.jsonl
python3 -B audit_pending_membership.py | cmp - union4300/pending-membership.audit.json
python3 -B audit_deleted.py union4300/chart union4300/pending-outer3.jsonl | cmp - union4300/pending-outer3.audit
python3 -B audit_deleted.py union4300/chart union4300/pending-outer4.jsonl | cmp - union4300/pending-outer4.audit
python3 -B audit_clone.py cap430-clone cap430-12only | cmp - clone.audit.jsonl
python3 -B audit_deleted.py cap430-clone/chart cap430-clone/projected-outer3.jsonl | cmp - cap430-clone/projected-outer3.audit
python3 -B - <<'PY'
from pathlib import Path
p=Path('cap430-clone');n,w,d,*_=map(int,(p/'chart').read_text().splitlines()[0].split())
(p/'rows').write_text((f'0 {d}\n')*(2*n*n*w))
PY
g++ -O3 -std=c++17 solver/independent-probe.cpp -o solver/check
solver/check cap430-clone/chart cap430-clone/rows 16 8 <cap430-clone/accepted-local.txt | cmp - cap430-clone/accepted-local.independent
echo 'PASS: independent exact safe-language, guard, outer-hole and local-cover records'
