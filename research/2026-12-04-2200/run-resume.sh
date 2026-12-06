#!/bin/bash
set -eu
home=${WORK_ROOT:-$PWD}
solver="$home/$1"
src="$home/$2"
out="$home/$3"
mkdir -p "$out"
cd "$out"
{ time PREFER_ATOMS="$src/preference.bin" MIDPOINT_PREFILTER=1 SWEEP_PRIORITY=1 PREFERENCE_VERIFIED=1 PREFERENCE_LIVE=1 SCOPE_THREADS="${SCOPE_THREADS:-3}" SCOPE_BATCH=112 SCOPE_RESUME="$src/${RESTART_NAME:-scope.state}" SCOPE_CHECKPOINT="$out/scope.state" SCOPE_CHECKPOINT_EVERY="${SCOPE_CHECKPOINT_EVERY:-30000}" \
"$solver" "$src/candidate.dat" "$src/seed.bin" "$src/demand.bin" "$4" "$out/out.bin" regular >stream.log 2>errors.log; } 2>time.log
