#!/usr/bin/env bash
set -euo pipefail
D=$(cd -- "$(dirname -- "$0")" && pwd)
R=$(realpath "${1:?repository root}")
W=$(realpath -m "${2:?new work directory}");mkdir "$W"
export BERSTEIN_REPO="$R"
xz -dc "$D/inputs/old-candidate.rows.xz" >"$W/old-candidate.rows"
xz -dc "$D/inputs/deletions.txt.xz" >"$W/deletions"
g++ -O2 -std=c++17 -I "$R/research/2026-12-20-width" "$D/probe_original.cpp" -o "$W/probe"
for mode in 2 split12 2-menu; do
  V="$W/$mode"
  python3 -B "$D/transfer.py" "$D/inputs" "$V" "$W/old-candidate.rows" "$mode"
  python3 -B "$D/audit_transfer.py" "$D/inputs/chart" "$V/chart" "$W/old-candidate.rows" "$V/candidate.rows" "$V/map.json" >"$V/transfer-audit.json"
  python3 -B "$D/probes.py" make "$W/deletions" "$V"
  if [[ "$mode" == 2 ]]; then
    "$W/probe" "$D/inputs/chart" "$W/old-candidate.rows" 8 8 <"$V/coarse.in" >"$W/coarse.log"
    cmp "$W/coarse.log" "$D/receipts/shape-coarse-independent.log"
    suffix="";stransfer=shape-transfer-audit;sresult=shape-probe-summary
  else
    suffix="-$mode";stransfer="shape-audit-$mode";sresult="shape-probe-$mode"
  fi
  "$W/probe" "$V/chart" "$V/candidate.rows" 8 8 <"$V/fine.in" >"$V/fine.log"
  cmp "$V/fine.log" "$D/receipts/shape-fine${suffix}-independent.log"
  python3 -B "$D/probes.py" summary "$V" "$W/coarse.log" "$V/fine.log" >"$V/summary.json"
  cmp "$V/summary.json" "$D/receipts/${sresult}.json"
  cmp "$V/transfer-audit.json" "$D/receipts/${stransfer}.json"
done
echo "All exact shape diagnostic probes reproduced; no closure claimed."
