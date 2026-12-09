#!/bin/bash
set -euo pipefail
d=/tmp/ber-dec9-1500;u=$BER_WORK/berstein_work;p=$u/numeric_20261207_2200
cd "$d/mid-$1"; r=$2; mx=$3; test -s seed.bin
mapfile -t w < endpoints
read -r L H < <(python -c 'import sys;from fractions import Fraction as F;print(*(str(F(x))for x in sys.argv[1:]))' "${w[@]}")
PREFER_BALANCE=1 MIN_DEMAND=1 python "$d/entry-split-local.py" candidate.dat candidate.json "$r" "$L" "$H" "$mx" seed.bin entry-fixed.json yes > search-fixed.json
node "$p/main/research/2026-12-03-w13-closed/src/audit-split-physical.mjs" candidate.dat candidate.json seed.bin entry-fixed.json "$L" "$H" "$r" > physical-fixed.json
date -u +%FT%TZ > prepared-fixed.utc
