#!/usr/bin/env bash
# Existing ordinary and rank-13 modules and pinned Mathlib must be compiled and on LEAN_PATH.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
cd "$root/source"
export LEAN_PATH="$PWD:${LEAN_PATH:?set LEAN_PATH to pinned ordinary and rank-13 proof directories and Mathlib}"
for module in HazelGuard35 HazelGuard35Replay HazelPad35 HazelMarkov35 HazelSpliceGeometry35 HazelSpliceSafe35 HazelSplice35 HazelBranch19 HazelBranchMarks HazelMarkedWords35 HazelPath35 HazelBranchPartition19 HazelBranchPackIO19 HazelBranchCached19 HazelBranchReplay19 HazelBranchProgress19 HazelBranchProgressReplay19 HazelBranchPartitionReplay19 HazelBranchResidual19 HazelLocalArrival35 HazelLongDonor HazelDuties35 HazelBranchWidth19 HazelBranchWidthReplay19 HazelFlagHeight19 HazelFlagCensus19 HazelFlagReplay19 HazelAtomRank19 HazelProtectOne19 HazelProtectReplay19 HazelProtectRecursive19 HazelProtectRecursiveReplay19 HazelProtectRecursiveCached19 HazelProtectPhaseReplay19 HazelActiveRun19 HazelRootSafety19 HazelLongTerminal19 HazelLongRecursiveCached19 HazelProtectLongReplay19 HazelArrivalReceipt19 HazelArrivalReplay19 HazelProtectLocalReplay19; do
  lean -o "$module.olean" "$module.lean"
done
