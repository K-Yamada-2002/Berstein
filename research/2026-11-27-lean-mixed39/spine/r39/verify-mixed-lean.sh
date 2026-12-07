#!/usr/bin/env bash
# Usage: verify-mixed-lean.sh BUILD_DIR [DATA_DIR]
set -euo pipefail
unset PYTHONOPTIMIZE R7_UNGROUPED
export LC_ALL=C LEAN_NUM_THREADS=1
here=$(cd -- "$(dirname -- "$0")" && pwd)
[[ $# == 1 || $# == 2 ]] || { echo 'usage: verify-mixed-lean.sh BUILD_DIR [DATA_DIR]' >&2; exit 2; }
: "${OUTWARD_BUILD_DIR:?Set to the already verified #52 Lean source build}"
: "${R7_WORKDIR:?Set to the pinned #40 build}"
: "${LEAN_PROJECT_ROOT:?Set to pinned upstream project}"
out=$(cd -- "$OUTWARD_BUILD_DIR" && pwd)
r7=$(cd -- "$R7_WORKDIR" && pwd)
project=$(cd -- "$LEAN_PROJECT_ROOT" && pwd)
mkdir -p -- "$1"
build=$(cd -- "$1" && pwd)
data=
if [[ $# == 2 ]]; then data=$(cd -- "$2" && pwd); fi
if [[ -n ${LEAN_BIN_DIR:-} ]]; then export PATH="$LEAN_BIN_DIR:$PATH"; fi
cd "$project"
lean="$(lake env lean --print-prefix)/bin/lean"
"$lean" --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
export LEAN_PATH="$build:$out:$r7/src:$r7/overlay:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
cd "$build"
cp "$here"/*.lean "$here"/../r46/*.lean "$here"/../r43/*.lean .
for f in R46Cases R46Guard R46Pad R46GrowingArms R46GrowingPerron R46RootData R46Physical \
  R46Receipt R46Both R46Combined DirectionalGuard GuardedFamilyArms GuardedFamilyPerron GuardedFamilyReceipt \
  R43Profile R43C{0,1,2,3,4,5,6} R43Pad R43Ready R43Roots R43Receipt \
  SymmetricRoot R39Profile R39Case{0,1,2,3,4} R39C5Base R39C5Part{0,1,2,3,4,5,6,7,8} \
  R39Case5 R39Pad R39Ready R39AtlasReuse R39Roots R39Receipt; do
  "$lean" -DautoImplicit=false -o "$f.olean" "$f.lean"
done
if [[ -n "$data" ]]; then
  (cd "$data"; sha256sum -c "$here/graph-sha256.txt")
  "$lean" --run "$here/R39AtlasIO.lean" "$data/candidate.dat" "$data/atlas.dat" "$data/adopted.bin"
fi
