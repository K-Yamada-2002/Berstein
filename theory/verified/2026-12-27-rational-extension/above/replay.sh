#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -BS verify.py | diff -u final-audit.json -
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
cat pairs-[0-9][0-9].txt > "$tmp"
[ "$(sha256sum "$tmp" | cut -d' ' -f1)" = 951d352f259c8e2b0d16124aeeee7eb9a2c0904a8481718f7dcb36ca9ec3dfe5 ]
python3 -BS summarize.py "$tmp" | diff -u summary.json -
