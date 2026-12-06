#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
mode=$1
export TIMEFORMAT=$'real_seconds %3R\nuser_seconds %3U\nsys_seconds %3S'
function stage(){
  local n=$1 threads=$2 batch=$3 every=$4
  printf '%s\n' "$(date -u +%FT%TZ)" > "logs/$mode$n.start"
  export SCOPE_THREADS=$threads SCOPE_BATCH=$batch SCOPE_CHECKPOINT_EVERY=$every SCOPE_CHECKPOINT="$PWD/$mode$n.state"
  local rc=0
  { time "$exe" candidate.dat mask.bin "$demand" "$n" "$mode$n.bin" regular; } >"logs/$mode$n.log" 2>&1 || rc=$?
  printf '%s=%s at %s\n' "$n" "$rc" "$(date -u +%FT%TZ)" >> "logs/$mode.outcomes"
  if [[ $rc == 0 ]]; then echo scoped-success; exit 0; fi
  if [[ $rc != 3 ]]; then tail -30 "logs/$mode$n.log"; exit "$rc"; fi
  test -s "$SCOPE_CHECKPOINT"
  sha256sum "$SCOPE_CHECKPOINT" >> "logs/$mode.outcomes"
  if [[ -n "${SCOPE_RESUME:-}" ]]; then rm -- "$SCOPE_RESUME"; fi
  rm -- "$mode$n.bin.partial"
  export SCOPE_RESUME="$SCOPE_CHECKPOINT"
}
if [[ $mode == broad ]]; then
  exe=../restored/parallel; demand=broad-demand.bin
  stage 30000 3 96 0
  stage 120000 3 96 60000
  stage 215000 4 96 60000
  stage 320000 4 96 40000
  stage 450000 4 96 45000
else
  exe=../restored/reflection; demand=demand.bin
  stage 100000 3 72 50000
  stage 185000 3 72 50000
  stage 340000 3 72 50000
  stage 460000 3 72 50000
fi
