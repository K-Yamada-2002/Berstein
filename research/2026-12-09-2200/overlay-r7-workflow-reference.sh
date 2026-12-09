#!/bin/bash
set -euo pipefail
s=$(cd -- "$(dirname -- "$0")" && pwd)
A=$(cd "$1" && pwd) # Complete exact fixture from Dec 3 #48, see its verify.sh.
checker=$2         # Absolute path to the scope-packed-index executable.
mkdir -p "$3";cd "$3"
[[ -z "$(ls -A)" ]] || exit 2
date -u +%FT%TZ > start
truncate -s $((60*60*281*32)) zero.bin
python3 "$A/restrict-product.py" "$A/full" candidate zero.bin zero-expanded.bin split 3121213 1212121 > projection.json
python3 "$A/audit-product.py" "$A/full" candidate > product.json
python3 "$s/overlay-r7.py" "$A/candidate" candidate seed.bin > seed.json
rm zero.bin zero-expanded.bin
PREFER_BALANCE=1 MIN_DEMAND=1 python3 "$s/entry-split.py" candidate.dat candidate.json 11133/12132 218673/50000 4373473241263/1000000000000 1 seed.bin entry.json yes > entry-propose.json
node "$A/audit-split-physical.mjs" candidate.dat candidate.json seed.bin entry.json 218673/50000 4373473241263/1000000000000 11133/12132 > entry-audit.json
sha256sum candidate.dat candidate.json seed.bin entry.json.demand > inputs.sha256
SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 SCOPE_BATCH=48 SCOPE_THREADS=2 SCOPE_CHECKPOINT="$PWD/overlay.zst" SCOPE_CHECKPOINT_ZSTD=1 SCOPE_CHECKPOINT_EVERY=40000 PREFERENCE_LIVE=1 PREFERENCE_ORBITS=1 PREFERENCE_VERIFIED=1 "$checker" candidate.dat seed.bin entry.json.demand 210000 overlay.bin regular > scope.log 2>scope.err
