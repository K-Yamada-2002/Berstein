#!/bin/bash
set -euo pipefail
d=$1;shift
home=${WORK_ROOT:-$PWD}
R=$home/repo/research/2026-12-03-w13-closed/src
mkdir -p "$d"
python3 "$R/restrict-product.py" donor/full "$d/candidate" donor/base-pref.bin "$d/preference.bin" split "$@" >"$d/input.json"
python3 "$R/audit-product.py" donor/full "$d/candidate" >"$d/audit-graph.json"
python3 - "$d" <<'PY'
import sys,pathlib
d=pathlib.Path(sys.argv[1]); n=int((d/'candidate.dat').open().readline().split()[1]); (d/'seed.bin').write_bytes(bytes([1])*(n*n*281*32))
PY
