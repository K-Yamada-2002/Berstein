#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "$0")" && pwd)
cd "$root"
temp=$(mktemp -d)
trap 'rm -rf -- "$temp"' EXIT
python3 emit-sharp-cases.py > "$temp/OutwardSharpCases.lean"
cmp "$temp/OutwardSharpCases.lean" OutwardSharpCases.lean
python3 emit-grow-geom.py OutwardSpliceGeom.lean > "$temp/OutwardGrowingGeom.lean"
cmp "$temp/OutwardGrowingGeom.lean" OutwardGrowingGeom.lean
for m in OutwardSharpAlgebra OutwardSharpTree OutwardSharpCases OutwardSharpGreedy OutwardSharpLex \
  OutwardSharpWindows OutwardSharpArms OutwardSharpUpper OutwardSharpReceipt OutwardGrowingGeom \
  OutwardGrowingArms OutwardGrowingMatch OutwardGrowingPerron OutwardSharpBoth OutwardCombined; do
  lean -DautoImplicit=false -o "$m.olean" "$m.lean"
done
case $# in
  0) ;;
  3) lean --run OutwardAtlasIO.lean "$@" ;;
  *) echo 'usage: verify-sharp-lean.sh [graph.dat atlas.dat bitmap.bin]' >&2; exit 2 ;;
esac
