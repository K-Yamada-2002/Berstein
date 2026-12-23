#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C LEAN_NUM_THREADS=1
here="$(cd -- "$(dirname -- "$0")" && pwd)"
test "$#" -eq 2
data="$(cd -- "$1" && pwd)"
mkdir -p "$2"
build="$(cd -- "$2" && pwd)"
export LEAN_PATH="$build:${LEAN_PATH:?Use the 4.32.1 #40 proof overlay and b19-pilot modules}"
lean --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
(cd "$data"; sha256sum -c "$here/data.sha256"; sha256sum -c "$here/atlas.sha256")
cd "$build"
python3 -B "$here/emit-entry.py" "$data" > B19Entry.lean
cmp B19Entry.lean "$here/B19Entry.lean"
cp "$here/"B19LeftJoin.lean .
lean -DautoImplicit=false -o B19Entry.olean B19Entry.lean
lean -DautoImplicit=false -o B19LeftJoin.olean B19LeftJoin.lean
lean --run "$here/B19EntryIO.lean" "$data/candidate.dat" "$data/atlas.dat" "$data/adopted.bin"
lean "$here/memo-axioms.lean"
