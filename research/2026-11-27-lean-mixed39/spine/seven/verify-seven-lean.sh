#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C LEAN_NUM_THREADS=1
unset R7_UNGROUPED PYTHONOPTIMIZE
here=$(cd -- "$(dirname -- "$0")" && pwd)
[[ $# == 1 || $# == 2 ]] || { echo 'usage: verify-seven-lean.sh BUILD_DIR [DATA_DIR]' >&2; exit 2; }
: "${MIXED_BUILD_DIR:?Set to the built #39/#42 overlay}"
: "${OUTWARD_BUILD_DIR:?Set to the built #52 overlay}"
: "${R7_WORKDIR:?Set to the pinned #40 build}"
: "${LEAN_PROJECT_ROOT:?Set to the pinned upstream project}"
outward=$(realpath "$OUTWARD_BUILD_DIR")
mixed=$(realpath "$MIXED_BUILD_DIR")
r7=$(realpath "$R7_WORKDIR")
project=$(realpath "$LEAN_PROJECT_ROOT")
mkdir -p "$1"
build=$(realpath "$1")
data=
if [[ $# == 2 ]]; then data=$(realpath "$2"); fi
if [[ -n ${LEAN_BIN_DIR:-} ]]; then export PATH="$LEAN_BIN_DIR:$PATH"; fi
cd "$project"
lean=$(lake env lean --print-prefix)/bin/lean
"$lean" --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
export LEAN_PATH="$build:$mixed:$outward:$r7/src:$r7/overlay:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
cd "$build"
cp "$here"/Seven*.lean .
mapfile -t generated < "$here/modules-split.txt"
for f in SevenProfile "${generated[@]}" SevenPad SevenReady SevenRoots SevenReceipt; do
  "$lean" -DautoImplicit=false -o "$f.olean" "$f.lean"
done
if [[ -n $data ]]; then
  (cd "$data"; sha256sum -c "$here/graph-sha256.txt")
  "$lean" --run "$here/SevenAtlasIO.lean" "$data/candidate.dat" "$data/atlas.dat" "$data/adopted.bin"
fi
