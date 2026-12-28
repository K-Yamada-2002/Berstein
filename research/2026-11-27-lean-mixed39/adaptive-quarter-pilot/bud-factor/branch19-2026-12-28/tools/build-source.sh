#!/bin/bash
set -euo pipefail
# Run from this stage's source directory with the pinned old proof objects
# and Mathlib on LEAN_PATH, and a writable destination for this stage.
out="${1:-.}"
mkdir -p "$out"
export LEAN_PATH="$(realpath "$out"):${LEAN_PATH:-}"
for m in HazelBankJoint19 HazelHybridFlagOnly19 HazelHybridFlagOnlyReplay19 HazelScheduledDuties19 HazelScheduledPhysical19 HazelScheduledStream19 HazelScheduledCut19 HazelAdoptedAtom19 HazelChosenPath19 HazelLocalSchedule19 HazelFullWitness19 HazelLocalSelector19 HazelGridSpec19 HazelScheduleAvoid19 HazelFirstCutFacts19 HazelBranchEndToEnd19 HazelScheduledGeometry19 HazelPrefixHeight19 HazelActualHeightTest19 HazelChosenHeight19; do
  lean -o "$out/$m.olean" "$m.lean" > "$out/$m.build.log" 2>&1
  if grep -Eq 'sorryAx|declaration uses `sorry`|^.*error:' "$out/$m.build.log"; then
    cat "$out/$m.build.log"; exit 1
  fi
done
