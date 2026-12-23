#!/usr/bin/env bash
# One pinned numerical release checkout and a fresh output directory.
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C
here="$(cd -- "$(dirname -- "$0")" && pwd)"
test "$#" -eq 2
num="$(cd -- "$1" && pwd)"
mkdir -p "$2"
data="$(cd -- "$2" && pwd)"
test "$(git -C "$num" rev-parse HEAD)" = 083669d57547acfb40c0aeb1a02b257acd90ace1
release="$num/research/2026-12-07-r7-prefix19"
source_dir="$num/research/2026-11-29-evening-palindrome/src"
AUDIT_JOBS=${AUDIT_JOBS:-2} AUDIT_WORKDIR="$data" bash "$release/verify.sh" --local-only
cp "$data/previous/previous/previous/base.dat" "$data/base.dat"
cp "$source_dir/generate-selective.py" "$data/generate-selective.py"
cd "$data"
sha256sum -c "$here/data.sha256"
sha256sum -c "$here/geometry-source.sha256"
python3 -B "$here/assemble-labels.py" . > periodic-labels.json
python3 -B "$here/shape-tags.py" . > shape-tags.log
python3 -B "$here/emit-sem-data.py" . > atlas.dat
sha256sum -c "$here/atlas.sha256"
