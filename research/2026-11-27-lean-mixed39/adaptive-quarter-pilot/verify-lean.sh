#!/usr/bin/env bash
# Run against the upstream submodule and a cached Mathlib Lake working directory.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
upstream=$(realpath "$1")
cache=$(realpath "$2")
lean=$(realpath "$3")
test "$(git -C "$upstream" rev-parse HEAD)" = 3d149dc34f94e67fee0bd2a9a51642a9ba8fd537
test "$(git -C "$cache/.lake/packages/mathlib" rev-parse HEAD)" = 520045ab14e26149ee970e2e617ca04b09bde5d6
"$lean" --version | grep 'commit f054605aea4b840552cca2e725580bffd1e1b704'
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/Berstein" "$tmp/HallRay/ContinuedFraction"
git -C "$upstream" show HEAD:Lean/Berstein/IntervalArithmetic.lean > "$tmp/Berstein/IntervalArithmetic.lean"
git -C "$upstream" show HEAD:Lean/Berstein/FractionalLinear.lean > "$tmp/Berstein/FractionalLinear.lean"
git -C "$upstream" show HEAD:Lean/Berstein/Markov.lean > "$tmp/Berstein/Markov.lean"
# Use the unchanged upstream CF proof with an import-only replacement for
# the umbrella Mathlib module, which is not built in the partial cache.
git -C "$upstream" show HEAD:Lean/HallRay/ContinuedFraction/Basic.lean > "$tmp/HallRay/ContinuedFraction/Basic.lean"
cp "$here/HallRayBasicImports.lean" "$tmp/HallRay/Basic.lean"
cp "$here"/Adaptive*.lean "$tmp"
node "$here/replay-chart.mjs" --check
python3 -B "$here/audit-window-tape.py" | diff -u "$here/window-tape.json" -
python3 -B "$here/audit-periodic-tape.py" | diff -u "$here/periodic-tape.json" -
python3 -B "$here/audit-hazel-sparse.py" | diff -u "$here/hazel-sparse.txt" -
python3 "$here/refine-grid-sample.py" "$here/AdaptiveSampleData.lean" > "$tmp/AdaptiveGridSample.lean"
cd "$tmp"
path=$(printf '%s:' "$cache"/.lake/packages/*/.lake/build/lib/lean "$cache"/.lake/packages/mathlib/.lake/packages/*/.lake/build/lib/lean)
export LEAN_PATH=".:${path%:}"
"$lean" -o Berstein/IntervalArithmetic.olean Berstein/IntervalArithmetic.lean
"$lean" -o Berstein/FractionalLinear.olean Berstein/FractionalLinear.lean
"$lean" -o HallRay/Basic.olean HallRay/Basic.lean
"$lean" -o HallRay/ContinuedFraction/Basic.olean HallRay/ContinuedFraction/Basic.lean
"$lean" -o Berstein/Markov.olean Berstein/Markov.lean
for name in AdaptiveQuarter AdaptiveSampleData AdaptiveSample AdaptiveTransport AdaptiveTransportData AdaptiveState0 AdaptiveGrid AdaptiveGridSample AdaptiveChart AdaptiveChartLabels AdaptiveTailPrefix AdaptiveDerivative AdaptivePhysicalSample AdaptiveInfiniteTails AdaptiveLiteralPath AdaptiveConcreteRow AdaptiveAnchors AdaptiveRealizedHop AdaptiveMaskData AdaptivePackedMasks AdaptiveGreedy AdaptiveExtrema AdaptiveCylinderExtrema AdaptiveVerifiedRow AdaptiveLanguage AdaptiveLanguageBinding AdaptiveMoreRows AdaptiveProgress AdaptiveLiteralRows AdaptiveLiteralSteps AdaptiveWindowGuard AdaptiveWindowMarkov AdaptiveWindowTape AdaptivePeriodicTape AdaptiveHazelPeriodic; do
  "$lean" -o "$name.olean" "$name.lean"
done

# Dependencies of the one-sided Perron argument, not of the table replay.
draft=$(dirname "$here")
for module in Berstein/CFInvariant Berstein/CFPrefixBounds Berstein/CylinderBound HallRay/ContinuedFraction/Mobius; do
  git -C "$upstream" show "HEAD:Lean/$module.lean" > "$tmp/$module.lean"
done
for name in FiniteGuardTree GuardPad20 GuardSplice20 GuardSpliceRealization20 UnrestrictedTail; do
  cp "$draft/$name.lean" "$tmp"
done
for name in PerronArithmetic PerronClassical; do
  cp "$draft/lean-r7/$name.lean" "$tmp"
done
for name in HallRay/ContinuedFraction/Mobius Berstein/CylinderBound Berstein/CFInvariant Berstein/CFPrefixBounds UnrestrictedTail FiniteGuardTree GuardSplice20 GuardPad20 GuardSpliceRealization20 PerronArithmetic PerronClassical AdaptiveHazelLagrange; do
  "$lean" -o "$name.olean" "$name.lean"
done

"$lean" -o AdaptiveWidthProjection.olean AdaptiveWidthProjection.lean
