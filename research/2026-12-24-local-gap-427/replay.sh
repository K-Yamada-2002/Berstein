#!/usr/bin/env bash
set -euo pipefail
D=$(cd -- "$(dirname -- "$0")" && pwd)
R=$(realpath "${1:?repository root}")
cd "$D"
lo=4.270854597005873;hi=4.270933450605317
for name in s6 s9-48; do
  python3 -B exact_local_gap.py "$name" 112 123 "$lo" "$hi" | diff -u "receipts/$name-local-gap-exact.json" -
  python3 -B audit_gap.py "$name" 112 123 "$lo" "$hi" | diff -u "receipts/$name-local-gap-wide.json" -
  B=$(tr ' ' ',' <"$name/bans")
  [[ "$name" == s6 ]] && guardname=six320 || guardname=s9-48
  python3 -B -S "$R/research/2026-12-04-finite-guard/finite-guard.py" 4268763/1000000 24 112/123 "$B" | diff -u "receipts/$guardname-endpoint-guard-python.json" -
  node "$R/research/2026-12-04-finite-guard/check-directed.mjs" 4268763/1000000 24 112/123 "$B" | diff -u "receipts/$guardname-endpoint-guard-node.json" -
done
python3 -B audit_gap.py s6 112 123 4.270052832380398 4.270052886931252 | diff -u receipts/s6-local-gap-near.json -
python3 -B audit_point.py 1132233 1222213 "$lo" "$hi" s6/bans s9-48/bans | diff -u receipts/local-gap-point-audit.json -
echo "Exact maximal local gaps and alternative common point verified; no spectral gap claimed."
