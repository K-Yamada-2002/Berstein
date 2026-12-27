#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -BS verify.py | diff -u final-audit.json -
python3 -BS farey_bound.py | diff -u farey-bound.json -
python3 -BS check_controls.py | diff -u graph-small-guard.json -
python3 -BS fiber_dimension.py | diff -u fiber-dimension.json -
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
cat pairs-[0-9][0-9].txt > "$tmp"
[ "$(sha256sum "$tmp" | cut -d' ' -f1)" = ce8577694cce2b34fda5adc99955d8b6b37e87cb819ff5ac5d4ff9026b7793dd ]
python3 -BS summarize.py "$tmp" | diff -u summary.json -
