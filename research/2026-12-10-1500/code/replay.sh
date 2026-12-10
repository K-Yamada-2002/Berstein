#!/bin/bash
set -euo pipefail
W=$(cd "$(dirname "$0")";pwd);cd "$W/$1";mode=$2
set +e
PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 SCOPE_REOPEN_FIRST=1 SCOPE_BATCH=48 SCOPE_THREADS=1 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 "$W/trace" "$mode.dat" seed.bin entry.json.demand 70000 "$mode.trace.bin" regular >"$mode.trace.log" 2>"$mode.trace.err"
x=$?
set -e
echo "$x" >"$mode.trace.exit"
sed -n 's/^delete //p' "$mode.trace.log" >"$mode.removals"
"$W/stock-removal" "$mode.dat" seed.bin entry.json.demand "$mode.removals" >"$mode.stock-removal.jsonl"
