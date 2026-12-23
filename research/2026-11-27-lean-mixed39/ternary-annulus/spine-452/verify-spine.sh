#!/usr/bin/env bash
# Run on an overlay that already builds Berstein's existing annulus,
# exact #53, and the five-band PatchedSpine theorem with the same Lean.
set -euo pipefail
export LC_ALL=C LEAN_NUM_THREADS=1
here=$(cd -- "$(dirname -- "$0")" && pwd)
test "$#" = 6
mkdir -p "$1"
build=$(realpath "$1")
ann=$(realpath "$2")
nine=$(realpath "$3")
atomic=$(realpath "$4")
short=$(realpath "$5")
upper=$(realpath "$6")
lean=${LEAN_BIN:-lean}
"$lean" --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
export LEAN_PATH="$build:${LEAN_PATH:?set prepared overlay dependencies}"
cd "$build"
while read -r f; do
  printf "Building %s\n" "$f"
  "$lean" -DautoImplicit=false --root="$here" -o "$f.olean" "$here/$f.lean"
done < "$here/modules.txt"
function check_inputs() {
  (cd "$1"; sha256sum -c "$2")
}
function run_graph() {
  local mod=$1; local data=$2; shift 2
  "$lean" --run "$here/$mod.lean" "$@" "$data/candidate.dat" "$data/atlas.dat" "$data/adopted.bin"
}
check_inputs "$nine" "$here/receipts/nine-inputs.sha256"
check_inputs "$atomic" "$here/receipts/atomic-inputs.sha256"
check_inputs "$short" "$here/receipts/short-inputs.sha256"
check_inputs "$upper" "$here/receipts/upper-inputs.sha256"
check_inputs "$ann" "$here/../all-scale/length4-sha256.txt"
run_graph FixedFloorIO "$nine" nine
run_graph FixedFloorIO "$atomic" atomic
run_graph Short313ReleaseIO "$short"
run_graph UpperReleaseIO "$upper"
run_graph RightAttachIO "$upper"
run_graph RightBridgeIO "$ann"
