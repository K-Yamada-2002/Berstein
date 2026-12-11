#!/bin/bash
set -euo pipefail
R=$(cd -- "$(dirname -- "$0")"&&pwd)
W=${1:?output directory}; mkdir -p "$W"; W=$(realpath "$W"); cd "$R/src"
g++ -std=c++17 -O3 audit-all-marks.cpp -lgmpxx -lgmp -o "$W/audit-all-marks"
B=1313,3131,21312,311131213,312131113,131212131,3121213,13111312121213,31113121212131113121212,131212121311131212
while read -r label lo ws;do
  python3 envelope.py "$B,${ws// /,}" 11133/12132 105 >"$W/$label.input.json"
  node audit-marked-general.mjs "$W/$label.input.json" >"$W/$label.cap.json"
  # Unquoted words here are an intentional list of separate literal bans.
  python3 sample-central.py "$lo" 4.37347324127 50000 2200000 $ws >"$W/$label.points.json"
  python3 audit-central.py "$W/$label.points.json" "$W/$label.cap.json" >"$W/$label.fractions.json"
  jq -r '.bins, (.witness[] | @tsv)' "$W/$label.points.json" >"$W/$label.tsv"
  "$W/audit-all-marks" "$W/$label.tsv" "$lo" 4.37347324127 >"$W/$label.all-marks.json"
done <"$R/chart-config.tsv"
