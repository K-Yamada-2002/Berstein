#!/bin/bash
set -euo pipefail
D=$(cd -- "$(dirname -- "$0")" && pwd)
E=$D/replay/research/2026-12-03-w13-closed/src/audit-split-physical.mjs
name=$1; lo=$(python3 -c 'import sys;from fractions import Fraction as F;print(F(sys.argv[1]))' "$2")
cd "$D/charts/$name"
for d in 5 8; do
 if [[ -s entry-$d.json.demand ]] && node "$E" candidate.dat candidate.json projected.bin "entry-$d.json" "$lo" 437347324127/100000000000 11133/12132 > "entry-$d.audit.json"; then
   cp "entry-$d.json.demand" start.demand
   break
 fi
done
