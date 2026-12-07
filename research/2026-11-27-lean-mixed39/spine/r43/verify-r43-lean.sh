#!/usr/bin/env bash
# Build the parent, #40 and sibling r46 modules at the same pinned Lean.
set -euo pipefail
cd -- "$(dirname -- "$0")"
export LEAN_PATH="$PWD:${LEAN_PATH:?set LEAN_PATH to the prepared parent, r46, #40 source and pinned Lake paths}"
export LEAN_NUM_THREADS=1
for m in DirectionalGuard GuardedFamilyArms GuardedFamilyPerron GuardedFamilyReceipt \
  R43Profile R43C0 R43C1 R43C2 R43C3 R43C4 R43C5 R43C6 R43Pad R43Ready R43Roots R43Receipt; do
  lean -DautoImplicit=false -o "$m.olean" "$m.lean"
done
case $# in
  0) ;;
  3) lean --run R43AtlasIO.lean "$@" ;;
  *) echo 'usage: verify-r43-lean.sh [graph.dat atlas.dat bitmap.bin]' >&2; exit 2 ;;
esac
