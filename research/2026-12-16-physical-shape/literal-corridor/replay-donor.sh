#!/usr/bin/env bash
# Reproduce the single-donor epsilon certificate without any numerical graph.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
cp "$here"/{corridor.py,find_donor.py,patch_mesh.py,verify_cert.py,audit_nested.py,nested7.json,segmented8.json,segmented-five8.json,ridge.json,five.json} .
python3 -B corridor.py --mode regression --depth 22 > regression.json
python3 -c 'import json; x=json.load(open("regression.json")); assert x["used"]==0 and x["nodes"]==7'
python3 -B corridor.py --depth 21 --width 5e-18 --mode macro \
  --root 1221111332322 1113211322323 --save single.txt
python3 -B patch_mesh.py single.txt 1e-18 repair.txt
python3 -B verify_cert.py repair.txt 1e-18 --single-donor
if python3 -B verify_cert.py repair.txt 1e-18 --single-donor --truncate; then
  echo 'truncated negative control was accepted' >&2
  exit 1
fi
python3 -B audit_nested.py nested7.json segmented8.json
CORRIDOR_BANS="$tmp/five.json" python3 -B audit_nested.py segmented-five8.json
