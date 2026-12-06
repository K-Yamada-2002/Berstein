#!/usr/bin/env bash
set -euo pipefail
D=/workspace/scratch/c24743a8cc3c/berstein_work/num_20261203_2200
name=$1;lo=$2;hi=$3;shift 3
q="below-w13/$name";mkdir -p "$q"
python3 research/2026-12-01-evening-numerical/source/restrict-product.py orig/full "$q/candidate" restored/adopted.bin "$q/mask.bin" split "$@" > "$q/build.log"
python3 research/2026-12-02-evening-controls/audit-product.py orig/full "$q/candidate" >> "$q/build.log"
python3 below-w13/find.py "$q" "$lo,$hi" 111321/121331 24 "$q/grafts.json" "$q/mask.bin" 95000 > "$q/grafts.log"
python3 below-w13/chain.py "$q" "$lo" "$hi" | tee "$q/chain.log"
if [[ -f "$q/entry.json" ]];then
 node research/2026-12-02-evening-controls/audit-split-physical.mjs "$q/candidate.dat" "$q/candidate.json" "$q/mask.bin" "$q/entry.json" "$(python3 -c 'from fractions import Fraction as F;import sys;print(F(sys.argv[1]))' "$lo")" "$(python3 -c 'from fractions import Fraction as F;import sys;print(F(sys.argv[1]))' "$hi")" 111321/121331 > "$q/entry-audit.log"
 python3 below-w13/preference.py "$q" orig/candidate "$D/broad-verified-795k.bin" > "$q/prefer.log"
fi
