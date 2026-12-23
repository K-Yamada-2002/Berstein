#!/usr/bin/env bash
# Rebuild in a separate directory with the already prepared #40 overlay.
# Usage: verify-outward-lean.sh BUILD_DIR [graph.dat atlas.dat adopted.bin]
set -euo pipefail
unset R7_UNGROUPED PYTHONOPTIMIZE
export LC_ALL=C LEAN_NUM_THREADS=1
here=$(cd -- "$(dirname -- "$0")" && pwd)
[[ $# == 1 || $# == 4 ]] || { echo 'usage: verify-outward-lean.sh BUILD_DIR [graph.dat atlas.dat adopted.bin]' >&2; exit 2; }
: "${R7_WORKDIR:?Prepare #40 with verify-r7-lean.sh, verify-w13-semantic.sh and verify-classical.sh}"
: "${LEAN_PROJECT_ROOT:?Set to pinned upstream Lean project}"
r7=$(cd -- "$R7_WORKDIR" && pwd)
proj=$(cd -- "$LEAN_PROJECT_ROOT" && pwd)
[[ -z ${LEAN_BIN_DIR:-} ]] || export PATH="$LEAN_BIN_DIR:$PATH"
mkdir -p -- "$1"
build=$(cd -- "$1" && pwd)
shift
args=()
for p in "$@"; do args+=("$(realpath "$p")"); done
cd -- "$proj"
lean="$(lake env lean --print-prefix)/bin/lean"
"$lean" --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
export LEAN_PATH="$build:$r7/src:$r7/overlay:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
cp "$here"/*.lean "$build/"
cd -- "$build"
python3 -B "$here/fixtures/emit-rational-cases.py"
cmp OutwardCases.lean "$here/OutwardCases.lean"
cmp Cases.json "$here/fixtures/rational-guard-cases.json"
for m in OutwardGuard OutwardCases OutwardAll OutwardRooted OutwardPoint OutwardPointExact \
  OutwardPad OutwardSpliceGeom OutwardPerron OutwardSuccessor OutwardRootData \
  OutwardReceipt OutwardClassicalReceipt; do
  "$lean" -DautoImplicit=false -o "$m.olean" "$m.lean"
done
python3 -B "$here/emit-sharp-cases.py" > generated-sharp.txt
cmp generated-sharp.txt OutwardSharpCases.lean
python3 -B "$here/emit-grow-geom.py" OutwardSpliceGeom.lean > generated-grow.txt
cmp generated-grow.txt OutwardGrowingGeom.lean
for m in OutwardSharpAlgebra OutwardSharpTree OutwardSharpCases OutwardSharpGreedy OutwardSharpLex \
  OutwardSharpWindows OutwardSharpArms OutwardSharpUpper OutwardSharpReceipt OutwardGrowingGeom \
  OutwardGrowingArms OutwardGrowingMatch OutwardGrowingPerron OutwardSharpBoth OutwardCombined OutwardExactValue; do
  "$lean" -DautoImplicit=false -o "$m.olean" "$m.lean"
done
if [[ ${#args[@]} == 3 ]]; then "$lean" --run OutwardAtlasIO.lean "${args[@]}"; fi
