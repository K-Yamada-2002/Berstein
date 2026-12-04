#!/usr/bin/env bash
set -eu
cd /tmp/bz0415
W="$PWD/repo/research/2026-12-03-w13-closed/src"
P="$PWD/repo/research/2026-11-29-evening-palindrome/src"
S="$PWD/repo/research/2026-12-03-2200/below-left-edge"
cd drop9
BANS=1313,21312,311131213,312131113,3131
python3 "$P/generate-selective.py" base "$BANS" --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 --grid 32 > build.log
python3 "$P/bands-atomic.py" base atom >> build.log
python3 "$P/add-balanced.py" atom full 3/2 >> build.log
python3 "$P/audit-input-unfolded.py" full.dat full.json >> build.log
python3 -c 'import pathlib; h=pathlib.Path("full.dat").open().readline().split(); n,l,r,t=map(int,(h[1],h[3],h[4],h[5])); pathlib.Path("all.bin").write_bytes(b"\1"* (n*n*(r-l+1)*t))'
python3 "$W/restrict-product.py" full candidate all.bin mask.bin split 12121 >> build.log
python3 "$W/audit-product.py" full candidate >> build.log
sed 's/3131,131212131/3131/' "$W/verify-sparse-guard.py" > guard-drop9.py
python3 guard-drop9.py 4.373456 5 11133/12132 12121 --bulk-extrema > guard.log
python3 "$S/trim-entry.py" . 4.373456,4.37347684 11133/12132 0 entry mask.bin 0 > entry.log
node "$W/audit-split-physical.mjs" candidate.dat candidate.json mask.bin entry.json 273341/62500 109336921/25000000 11133/12132 >> entry.log
