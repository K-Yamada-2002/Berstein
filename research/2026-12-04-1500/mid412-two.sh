#!/bin/bash
set -eu
cd /tmp/bz0415
P="$PWD/repo/research/2026-11-29-evening-palindrome/src"
S="$PWD/repo/research/2026-12-03-2200/below-left-edge"
cd mid412-two
python3 "$P/generate-selective.py" base 13,31 --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 --grid 32 > build.log
python3 "$P/bands-atomic.py" base atom >> build.log
python3 "$P/add-balanced.py" atom candidate 3/2 >> build.log
python3 "$P/audit-input-unfolded.py" candidate.dat candidate.json >> build.log
python3 -c 'import pathlib; h=pathlib.Path("candidate.dat").open().readline().split(); n,l,r,t=map(int,(h[1],h[3],h[4],h[5])); pathlib.Path("mask.bin").write_bytes(b"\1"* (n*n*(r-l+1)*t))'
python3 "$S/find-any.py" . 4.118,4.122 12/22 18 grafts.json mask.bin 25000 > grafts.log
