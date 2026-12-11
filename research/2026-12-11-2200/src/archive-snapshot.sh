#!/bin/bash
set -euo pipefail
D=$(cd "$(dirname "$0")/.." && pwd);cd "$D"
mkdir -p snapshot/checkpoint-info
file=snapshot/checkpoint-info/headers.jsonl
: > "$file"
for item in 'edge-alternate/resume22-next.zst:edge-alternate.inputs.sha256' 'q-or/q-next.zst:' 'rare-predecessor/resume22-next.zst:rare-predecessor.inputs.sha256';do
 f=${item%:*};m=${item#*:};n=${f%/*};d=snapshot/charts/$n
 test -s "charts/$f"
 mkdir -p "$d"
 # Every new checkpoint is published by rename, so the hard link seals these bytes.
 ln "charts/$f" "$d/${f##*/}"
 zstd -tq "$d/${f##*/}"
 python3 new/checkpoint-header.py "$d/${f##*/}" >>"$file"
 if [[ -n $m ]];then cp "checkpoint-info/$m" "snapshot/checkpoint-info/$n.inputs.sha256"
 else
 (cd "charts/$n";if [[ $n == q-or ]];then sha256sum candidate.dat projected.bin start.demand;else sha256sum candidate.dat candidate.json projected.bin start.demand;fi) >"snapshot/checkpoint-info/$n.inputs.sha256"
 fi
done
cat >snapshot/checkpoint-info/README.txt <<'EOF'
Exploratory only. Do not use this archive as a proof certificate.
The branch README, input SHA files and matching source reconstruct the inputs.
Scope snapshots contain old-format raw bitmap bytes (despite in-memory bit packing).
The q-or and rare-predecessor budgets and late support cascades are separate.
The alternate uses the original fully stock-pruned child mask.
EOF
(cd snapshot;sha256sum charts/*/*.zst >checkpoint-info/checkpoints.sha256)
tar -C snapshot -cf Berstein-2026-12-11-2200-scope-checkpoint.tar checkpoint-info charts
sha256sum Berstein-2026-12-11-2200-scope-checkpoint.tar
wc -c Berstein-2026-12-11-2200-scope-checkpoint.tar
cat "$file"
