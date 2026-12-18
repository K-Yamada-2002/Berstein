#!/usr/bin/env bash
# Uses only the frozen numerical tree; neither check writes to any checkout.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
numeric=$(realpath "$1")
pin=2f55605b49905f87ae8c56c715b756746de44a31
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
for f in generate-selective.py bands-atomic.py add-balanced.py pack.py audit-closure.cpp; do
  git -C "$numeric" show "$pin:research/2026-11-29-evening-palindrome/src/$f" > "$f"
done
for f in cuts.py verify.cpp; do
  git -C "$numeric" show "$pin:research/2026-12-12-adaptive-bins/$f" > "$f"
done
git -C "$numeric" ls-tree --name-only "$pin:research/2026-12-12-adaptive-bins" |
  grep '^rows.xz.b64.part-' | LC_ALL=C sort | while read -r file; do
    git -C "$numeric" show "$pin:research/2026-12-12-adaptive-bins/$file"
  done | base64 -d | xz -d > rows
python3 -B generate-selective.py g-orig 1313,3131,21312,31113121,12131113,21113121,12131112 --memory 2 --depth 4 --spine 10 --grid 64 --width 155 --pitch 509/500 --shape-steps 12 >generation.log
python3 -B bands-atomic.py g-orig g-atom
python3 -B add-balanced.py g-atom g 3/2
sha256sum --check <<'DIGESTS'
243a02308e74538a67191b8651050a888fc704b940f2587ba935b92c255b5a32  g.dat
5e338a54e0e8fb5a148b8cb323462ed0937227a20dc3397fbb5150da1b38182a  rows
DIGESTS
python3 -B cuts.py g.json 4 >cuts
python3 -B "$here/extract-more-rows.py" verify.cpp >more.cpp
"${CXX:-c++}" -O2 -std=c++17 more.cpp -o more
./more g.dat cuts rows | diff -u "$here/more-rows.txt" -
python3 -B "$here/literals.py" >literal.log
python3 -B "$here/emit_literal_rows.py" | diff -u "$here/AdaptiveLiteralRows.lean" -
if [[ "${2:-}" == "--closure" ]]; then
  python3 -B "$here/probe-literal-closure.py" verify.cpp >probe.cpp
  "${CXX:-c++}" -O2 -std=c++17 probe.cpp -o probe
  for cap in 256 2048; do
    for mode in plain trim; do
      ./probe g.dat cuts rows 9 -155 21 "$cap" "$mode"
      ./probe g.dat cuts rows 175 -43 2 "$cap" "$mode"
    done
  done | diff -u "$here/literal-closure.ndjson" -
fi
