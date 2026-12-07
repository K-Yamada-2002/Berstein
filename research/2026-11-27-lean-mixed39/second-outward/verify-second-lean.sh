#!/usr/bin/env bash
# Reuse the #52 build and the same pinned #40 environment.
# Usage: verify-second-lean.sh BUILD_DIR [GRAPH_DIR]
set -euo pipefail
unset PYTHONOPTIMIZE R7_UNGROUPED
export LC_ALL=C LEAN_NUM_THREADS=1
here=$(cd -- "$(dirname -- "$0")" && pwd)
[[ $# == 1 || $# == 2 ]] || { echo 'usage: verify-second-lean.sh BUILD_DIR [GRAPH_DIR]' >&2; exit 2; }
: "${OUTWARD_BUILD_DIR:?Rebuild the adjacent outward directory first}"
: "${R7_WORKDIR:?Use the prepared #40 overlay}"
: "${LEAN_PROJECT_ROOT:?Set to the pinned upstream Lean project}"
outward=$(cd -- "$OUTWARD_BUILD_DIR" && pwd)
r7=$(cd -- "$R7_WORKDIR" && pwd)
proj=$(cd -- "$LEAN_PROJECT_ROOT" && pwd)
[[ -z ${LEAN_BIN_DIR:-} ]] || export PATH="$LEAN_BIN_DIR:$PATH"
mkdir -p -- "$1"
build=$(cd -- "$1" && pwd)
data=
if [[ $# == 2 ]]; then data=$(cd -- "$2" && pwd); fi
cd "$proj"
lean="$(lake env lean --print-prefix)/bin/lean"
"$lean" --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
export LEAN_PATH="$build:$outward:$r7/src:$r7/overlay:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
cp "$here"/*.lean "$build/"
cd "$build"
python3 -B "$here/fixtures/emit-chunks.py" "$here/fixtures/case-trees.json"
sha256sum -c "$here/fixtures/case-source-sha256.txt"
for m in SecondProfile SecondTree SecondGreedy SecondLex SecondWindows SecondArms \
  SecondCases{0,1,2,3,4,5,6,7,8,9} SecondCases SecondUpper OutwardSecondRootData SecondReceipt \
  FlexibleSpliceGeom FlexibleSpliceMatch FlexibleFamilyArms FlexibleFamilyPerron \
  SecondPad SecondBoth SecondControls SecondCombined; do
  "$lean" -DautoImplicit=false -o "$m.olean" "$m.lean"
done
if [[ -n "$data" ]]; then
  (cd "$data"; sha256sum -c "$here/graph-sha256.txt")
  "$lean" --run SecondAtlasIO.lean "$data/candidate.dat" "$data/atlas.dat" "$data/adopted.bin"
fi
