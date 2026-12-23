#!/usr/bin/env bash
# LEAN_PATH must already contain the built ../ternary-annulus overlay
# and its dependencies, as from ../verify-annulus.sh.
set -euo pipefail
export LC_ALL=C LEAN_NUM_THREADS=1
here=$(cd -- "$(dirname -- "$0")" && pwd)
test "$#" = 2
data=$(realpath "$1")
mkdir -p "$2"
work=$(realpath "$2")
lean=${LEAN_BIN:-lean}
"$lean" --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
(cd "$data" && sha256sum -c "$here/length4-sha256.txt")
export LEAN_PATH="$work:${LEAN_PATH:?point to the completed annulus overlay}"
cd "$work"
for module in RealRowFromNormalizedDen AnnulusAddresses AnnulusExactCuts AnnulusPhysicalEndpoints AnnulusFormulaLink AnnulusScaleMath AnnulusScaleRows AnnulusActualRows AnnulusScaleGlue AnnulusRelease AnnulusReuseData Reuse1211GuardBase Reuse1211GuardPart0 Reuse1211GuardPart1 Reuse1211GuardPart2 Reuse1211GuardBulk Reuse1211Guard Reuse1212GuardBase Reuse1212GuardPart0 Reuse1212GuardPart1 Reuse1212GuardPart2 Reuse1212GuardBulk Reuse1212Guard AnnulusReuse AnnulusAtlasParser; do
  "$lean" --root="$here" -DautoImplicit=false -o "$work/$module.olean" "$here/$module.lean"
done
"$lean" --run "$here/AnnulusJoinedIO.lean" "$data/candidate.dat" "$data/atlas.dat" "$data/adopted.bin"
