#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sym=${SYM_DIR:-../2026-12-24-arm-symmetry}
python3 -B "$sym/symmetry_exact.py" toy.graph toy-sym.sym.closed toy-sym.proof toy-sym.inverse --affine-toy --mirror-ordinary
python3 -B "$sym/symmetry_exact.py" toy.graph toy-virtual.sym.closed toy-virtual.proof toy-virtual.inverse --affine-toy --mirror-ordinary | diff -u toy-virtual.audit.json -
python3 -B compare_toy_area.py | diff -u toy-area.json -
python3 -B "$sym/symmetry_sample.py" "$sym/x-full-m3-.04.graph" virtual-local-sample.json
if [ "$#" -eq 2 ]; then
  python3 -B candidate_state_audit.py "$1" --root 17992705 | diff -u x-full24-sym.audit.json -
  python3 -B candidate_state_audit.py "$2" --root 17992705 | diff -u x-full24-virtual.audit.json -
fi
