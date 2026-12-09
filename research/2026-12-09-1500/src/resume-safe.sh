#!/bin/bash
set -eu
D=/tmp/ber-dec9-1500; w=$1; lim=$2; src=$3; key=$4
cd "$D/$w"; test -s "$src"; test -x "$D/scope-compact"; date -u +%FT%TZ > "$key.begin"
ulimit -v 3500000
set +e
PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 SCOPE_REOPEN_FIRST=1 PREFERENCE_ORBITS=1 PREFER_ATOMS="$PWD/prefer.bin" SCOPE_BATCH=48 SCOPE_THREADS=1 SCOPE_RESUME="$PWD/$src" SCOPE_RESUME_ZSTD=1 SCOPE_CHECKPOINT="$PWD/$key.zst" SCOPE_CHECKPOINT_ZSTD=1 SCOPE_CHECKPOINT_EVERY=20000 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 SCOPE_REV_COMPACT=200000 "$D/scope-compact" candidate.dat projected.bin demand.bin "$lim" "$key.bin" regular > "$key.jsonl" 2> "$key.err"
e=$?;echo "$e" > "$key.exit"; date -u +%FT%TZ > "$key.end";exit "$e"
