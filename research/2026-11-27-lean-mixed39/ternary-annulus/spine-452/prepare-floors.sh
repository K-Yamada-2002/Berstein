#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(git -C "$here" rev-parse --show-toplevel)
test "$#" = 1
mkdir -p "$1"
work=$(realpath "$1")
old="$repo/research/2026-11-26-atomic-floor"
for case in nine atomic; do
  d="$work/$case"; mkdir -p "$d"; cd "$d"
  if [[ $case = nine ]]; then
    ban=313,312131213; spine=10
    mask=c937277b8bb7b18ab4f26ef05d9c06b609939799de9ae4b3612144f6c741738d
    graph=944dea7b67cc989cf7884a56826ede15f3339ae0167bad50cd5579c0b3344bcb
    reports="$repo/research/2026-11-27-nine-floor"
    cp "$reports/grouped/grouped-roots.json" chain.json
  else
    ban=313,12131213121; spine=8
    mask=a0e5ff07122e273c5a6b838f144e1d56556c581234e0296a3ecd277a959bb976
    graph=8beb661b678ad2d1a08be9a541a5127cf03b9541bd30665414c67d7ba04f2b80
    reports="$old"; cp "$reports/chain.json" chain.json
  fi
  python3 -B "$old/generate.py" base "$ban" --memory 2 --depth 4 --spine "$spine" --width 140 --pitch 51/50 --shape-steps 10
  python3 -B "$old/bands-atomic.py" base atomic
  python3 -B "$old/add-balanced.py" atomic candidate 3/2
  python3 -B "$old/pack.py" unpack "$reports/adopted.bits.xz.b64" adopted.bin "$mask"
  echo "$graph  candidate.dat" | sha256sum -c -
  cp "$old/generate.py" generate-selective.py
  cp "$here/proposers/$case/"{direct_cert,assemble-labels,shape-tags,emit-sem-data}.py .
  python3 -B assemble-labels.py . > periodic-labels.json
  python3 -B shape-tags.py . > shape-tags.json
  python3 -B emit-sem-data.py . > atlas.dat
  sha256sum -c "$here/receipts/$case-inputs.sha256"
done
