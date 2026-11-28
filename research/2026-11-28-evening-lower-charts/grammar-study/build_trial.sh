#!/usr/bin/env bash
set -euo pipefail
b="$1"; dir="$2"; mkdir -p "$dir"; cd "$dir"
printf '%s\n' "$b" >bans
python ../src/max-background-queue.py "$(cat bans)" >background.json
python ../src/generate-selective.py base "$(cat bans)" --shape-steps 10 >generation.log
python ../src/bands-atomic.py base atom
python ../src/add-balanced.py atom candidate 3/2
python ../src/ratio-grid.py candidate
sha256sum candidate.dat >pins.log
python ../src/pad-live.py candidate.json padding-map.json >padding.log
python ../src/seed-quotient.py ../reference/candidate.json candidate.json ../reference/surgery-cont.alive.bin candidate-seed.bin >seed.log
