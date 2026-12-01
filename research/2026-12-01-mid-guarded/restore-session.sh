#!/usr/bin/env bash
# Rebuild numerical graphs and restore the pinned discovery masks, not proofs.
# PRE=exact #44 src path; R=private Nov30 22 JST archive; NAMED=local graph root
# For 'sharp' provide the original #44 adopted mask as BOOK44.
set -euo pipefail
a=$(cd -- "$(dirname -- "$0")" && pwd)
PRE=${PRE:?path to pinned #44 src}
export PRE
chart=$1; W=$2; mkdir -p "$W"; cd "$W"
gen(){
 local dst=$1 b=$2 d=$3 w=$4 grid=$5
 python3 -B "$PRE/generate-selective.py" base "$b" --memory 2 --depth "$d" --spine 10 --width "$w" --pitch 51/50 --shape-steps 10 --grid "$grid" >gen.log
 python3 -B "$PRE/bands-atomic.py" base atom
 python3 -B "$PRE/add-balanced.py" atom "$dst" 3/2
}
crop(){
 local from=$1 to=$2 l=$3 h=$4
 size=$(awk 'NR==1{print $2*$2*($5-$4+1)*$6}' "$from.dat");truncate -s "$size" pad.bin
 python3 -B "$a/src/replay-corridor.py" "$from" "$to" "$l" "$h" pad.bin clipped.bin
 rm pad.bin clipped.bin
}
B2=131,313
B13=131,32312,21323,31322,22313,31323,32313,313211,112313,313212,212313,33132,23133
B44=1313,21312,311131213,312131113,3131,131212131
case "$chart" in
 mid13-two) gen candidate "$B13" 4 105 32 ;;
 mid2-terminal) gen candidate "$B2" 4 105 32 ;;
 short-bridge-first) gen candidate 1312,1313,2131,3131 4 105 32 ;;
 mid2-64-terminal) gen candidate "$B2" 4 105 64 ;;
 ambient-terminal) gen uncut 131,31323,32313 4 105 32; crop uncut candidate -105 104 ;;
 upper-terminal|upper-bound-checked)
   gen uncut 1313,21312,3131,31113 5 190 32; crop uncut wide -190 189; crop wide candidate -149 148
   : "${R:?path to Nov30, 22 JST archive where previous cropped17 seed is stored}"
   python3 -B "$R/restore-mask.py" "$R/staged-masks" cropped17-terminal base-known.bin
   if [[ "$chart" == upper-terminal ]]; then
     python3 -B "$a/src/pack-delta-mask.py" unpack "$a/staged-masks" upper-bound-checked previous-fold.bin base-known.bin
     mv previous-fold.bin base-known.bin
   fi
   ;;
 sharp-first|sharp-terminal)
   : "${BOOK44:?original independently audited #44 raw adopted mask}"
   gen base44 "$B44" 4 140 32
   sha256sum base44.dat "$BOOK44"
   python3 -B "$a/src/restrict-product.py" base44 candidate "$BOOK44" base-known.bin static 2131113121213 3121213111312
   ;;
 *) exit 2 ;;
esac
python3 -B "$a/src/ratio-grid.py" candidate
extra=()
[[ -e base-known.bin ]] && extra+=(base-known.bin) || true
python3 -B "$a/src/pack-delta-mask.py" unpack "$a/staged-masks" "$chart" resume.bin "${extra[@]}"
python3 - "$a/staged-masks/$chart.json" <<'PY'
from pathlib import Path
import hashlib,json,sys
m=json.load(open(sys.argv[1]))
assert hashlib.sha256(Path('candidate.dat').read_bytes()).hexdigest()==m['graph_sha256']
assert hashlib.sha256(Path('resume.bin').read_bytes()).hexdigest()==m['mask_sha256']
print(m['name'],m['adopted'],'non-closed discovery rows restored')
PY
