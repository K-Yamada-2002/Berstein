#!/usr/bin/env bash
set -euo pipefail
prev=$1
new=$2
out=$3
tag=$4
file=$5
cp "$file" "$out/$tag.snapshot.bin"
sha256sum "$new.dat" "$out/$tag.snapshot.bin" >"$out/$tag.hash"
spec=$(cat "$(dirname "$0")/../roots41.txt")
export PYTHONPATH="$prev/src"
python "$(dirname "$0")/bind-fold.py" "$new" "$out/$tag.snapshot.bin" 3 4.09688 4.10008 "$spec" "$out/$tag.candidates.json" >"$out/$tag.bind.log"
for bounds in "4.09688 4.10008" "4.09999 4.10001"; do
 read -r l h <<<"$bounds"; target="$out/$tag.$l"
 GUARD_AUTOMATON=1 GUARD_BANS=131,132,231 python "$prev/src/guarded-chain.py" "$l" "$h" "$target.chain.json" "$out/$tag.candidates.json" >"$target.log"
done
