#!/bin/bash
set -euo pipefail
P=$(realpath ../numeric_20261207_2200)
E="$P/main/research/2026-12-03-w13-closed/src/audit-split-physical.mjs"
D=/tmp/ber1207e/today
B=/tmp/ber1207e/current
X="$D/simplify-18";cd "$X"
for ((i=0;i<200;i++));do [[ -s scope.bin || -s scope.bin.partial ]] && break; sleep 2;done
[[ -s scope.bin || -s scope.bin.partial ]] || exit 2
if [[ ! -s scope.bin ]]; then
 PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 SCOPE_REOPEN_FIRST=1 PREFERENCE_ORBITS=1 PREFER_ATOMS="$X/prefer.bin" SCOPE_BATCH=48 SCOPE_THREADS=4 SCOPE_CHECKPOINT="$X/deeper.zst" SCOPE_CHECKPOINT_ZSTD=1 SCOPE_RESUME_ZSTD=1 SCOPE_RESUME="$X/scope.zst" SCOPE_CHECKPOINT_EVERY=40000 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 "$D/scope-orbit-preference" candidate.dat projected.bin entry.json.demand 750000 scope-deeper.bin regular >deeper.jsonl 2>deeper.err
 mv scope-deeper.bin scope.bin
fi
node "$E" candidate.dat candidate.json scope.bin entry.json 2186736620631/500000000000 109336921/25000000 11133/12132 >final-entry-audit.json
zstd -3q -f scope.bin -o final-mask.zst
states=$(awk 'NR==1{print $2*$2}' candidate.dat)
for ((i=0;i<8;i++));do a=$((states*i/8));b=$((states*(i+1)/8)); "$B/stock-reclose" candidate.dat scope.bin "$a" "$b" scope.bin >"audit-$i.out" 2>"audit-$i.err" & jobs[i]=$!;done
ec=0
for p in "${jobs[@]}";do wait "$p" || ec=1;done
echo "$ec" >audit.exit
exit "$ec"
