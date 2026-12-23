#!/usr/bin/env bash
set -euo pipefail
# Argument: a checkout with the integrated numerical commit in its object store.
here=$(cd -- "$(dirname -- "$0")" && pwd)
numeric=$(realpath "$1")
pin=2f55605b49905f87ae8c56c715b756746de44a31
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
for f in generate-selective.py bands-atomic.py add-balanced.py pack.py audit-closure.cpp; do
  git -C "$numeric" show "$pin:research/2026-11-29-evening-palindrome/src/$f" > "$f"
done
for f in cuts.py verify.cpp unsplit.py; do
  git -C "$numeric" show "$pin:research/2026-12-12-adaptive-bins/$f" > "$f"
done
git -C "$numeric" ls-tree --name-only "$pin:research/2026-12-12-adaptive-bins" |
  grep '^rows.xz.b64.part-' | LC_ALL=C sort | while read -r file; do
    git -C "$numeric" show "$pin:research/2026-12-12-adaptive-bins/$file"
  done | base64 -d | xz -d > rows
python3 generate-selective.py g-orig 1313,3131,21312,31113121,12131113,21113121,12131112 --memory 2 --depth 4 --spine 10 --grid 64 --width 155 --pitch 509/500 --shape-steps 12 > generation.log
python3 bands-atomic.py g-orig g-atom
python3 add-balanced.py g-atom g 3/2
sha256sum --check <<'DIGESTS'
243a02308e74538a67191b8651050a888fc704b940f2587ba935b92c255b5a32  g.dat
5e338a54e0e8fb5a148b8cb323462ed0937227a20dc3397fbb5150da1b38182a  rows
DIGESTS
python3 cuts.py g.json 4 > cuts
python3 -c 'import unsplit; print(unsplit.check())'
python3 "$here/instrument.py" verify.cpp > extract.cpp
"${CXX:-c++}" -O2 -std=c++17 extract.cpp -o extract
./extract g.dat cuts rows > witness.txt
cmp "$here/witness.txt" witness.txt
python3 "$here/audit-transport.py"
cp "$here/audit-transport.py" .
python3 "$here/emit-lean.py" < witness.txt > AdaptiveSampleData.lean
python3 "$here/emit-transport.py" > AdaptiveTransportData.lean
cmp "$here/AdaptiveSampleData.lean" AdaptiveSampleData.lean
cmp "$here/AdaptiveTransportData.lean" AdaptiveTransportData.lean
python3 "$here/extract-mask-bytes.py" rows witness.txt > AdaptiveMaskData.lean
cmp "$here/AdaptiveMaskData.lean" AdaptiveMaskData.lean
python3 "$here/check-literal-example.py" rows
python3 "$here/extract-more-rows.py" verify.cpp > more.cpp
"${CXX:-c++}" -O2 -std=c++17 more.cpp -o more
./more g.dat cuts rows > more-rows.txt
cmp "$here/more-rows.txt" more-rows.txt
python3 "$here/audit-more-rows.py"
