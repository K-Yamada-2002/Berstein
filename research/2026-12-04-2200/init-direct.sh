#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
work=${WORK_ROOT:-$PWD}
folder=$1; words=$2
O=$work/repo/research/2026-11-29-evening-palindrome/src
mkdir -p "$folder"
cd "$folder"
python3 -B "$O/generate-selective.py" base "$words" --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 --grid 32
python3 -B "$O/bands-atomic.py" base atom
python3 -B "$O/add-balanced.py" atom candidate 3/2
python3 -B "$O/audit-input-unfolded.py" candidate.dat candidate.json >audit-input.json
python3 -B - <<'PY'
from pathlib import Path
n=int(Path('candidate.dat').open().readline().split()[1]);N=n*n*281*32
Path('seed.bin').write_bytes(bytes([1])*N)
Path('preference.bin').write_bytes(bytes(N))
print(n,N)
PY
