#!/usr/bin/env bash
# First build the parent lean-outward and pinned #40 source/overlay.
set -euo pipefail
cd -- "$(dirname -- "$0")"
export LEAN_PATH="$PWD:${LEAN_PATH:?set LEAN_PATH to the prepared parent, #40 source, overlay, and pinned Lake paths}"
temp=$(mktemp -d)
trap 'rm -rf -- "$temp"' EXIT
cp emit-r46-cases.py "$temp"
(cd "$temp" && python3 emit-r46-cases.py)
cmp R46Cases.lean "$temp/R46Cases.lean"
for m in R46Cases R46Guard R46RootData R46Pad R46Physical R46GrowingArms R46GrowingPerron R46Receipt R46Both R46Combined; do
  lean -DautoImplicit=false -o "$m.olean" "$m.lean"
done
case $# in
  0) ;;
  3) lean --run R46AtlasIO.lean "$@" ;;
  *) echo 'usage: verify-r46-lean.sh [graph.dat atlas.dat bitmap.bin]' >&2; exit 2 ;;
esac
