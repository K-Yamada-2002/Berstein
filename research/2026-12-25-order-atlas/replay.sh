#!/bin/bash
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd); R=$(realpath "$1"); O=$(realpath -m "$2");mkdir -p "$O";cd "$O"
python3 -B "$D/bind.py" "$R" "$D" "$O" > bind.json
cmp bind.json "$D/bind.json"
python3 -B "$D/guard.py" "$R" "$D" > guard.json;cmp guard.json "$D/guard.json"
A="$R/research/2026-12-24-atlas-diagnosis/source"
: > empty.jsonl
python3 -B "$A/make_atlas.py" chart "$D/root-binding.json" empty.jsonl 7 16 10 1 support.atlas > atlas.json
cmp support.atlas "$D/support.atlas"
python3 -B "$A/audit_atlas.py" chart support.atlas "$D/root-binding.json" 7 10 1 > atlas.audit.json
cmp atlas.audit.json "$D/atlas.audit.json"
python3 -B "$D/expand.py" "$D" "$O"
python3 -B "$D/make_atlas_focus.py" "$R/research/2026-12-24-run-mask/source" source
python3 -B "$D/make_order.py" source order-source
python3 -B "$D/make_projection.py" "$O" project-source
cp "$D/probe_project.cpp" "$D/audit_captures.cpp" .
g++ -O3 -std=c++17 probe_project.cpp -o probe
g++ -O3 -std=c++17 order-source/sparse-focus.cpp -o order-focus
env WAVE_SHAPE_ATLAS="$O/support.atlas" HAZEL_GEOMETRY_MASK="$O/geometry" ORDER_ALLOWED_ROWS="$D/order-query-ids" ./probe chart projection.rows 16 8 < "$D/order-targets" > probe.txt
cmp probe.txt "$D/order-receipts.txt"
python3 -B "$D/summary.py" "$D" "$O" > pre-summary.json
python3 -B "$A/make_verifier.py" "$R/research/2026-12-20-width/verify.cpp" verify-atlas.cpp
g++ -O3 -std=c++17 audit_captures.cpp -o audit
./audit chart empty.rows support.atlas 8 < donors.txt > audit.txt
cmp audit.txt "$D/order-audit.txt"
python3 -B "$D/summary.py" "$D" "$O" > summary.json
cmp summary.json "$D/summary.json"
