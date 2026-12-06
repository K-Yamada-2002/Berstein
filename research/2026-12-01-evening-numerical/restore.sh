#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
PRE=${PRE:-"$repo/research/2026-11-29-evening-palindrome/src"}
name=$1; W=$2
width=105; base_name=
case "$name" in
  bridge-terminal) bans=1312,1313,2131,3131; base_name=bridge-recent ;;
  bridge-recent|bridge-r6-controls) bans=1312,1313,2131,3131 ;;
  mid323-recent|mid323-controls) bans=131,323 ;;
  mid323-wide-terminal) bans=131,323; width=180; base_name=mid323-wide-recent ;;
  sharp11-terminal) bans=1313,21312,311131213,312131113,3131,131212131; width=140 ;;
  mid323-wide-recent) bans=131,323; width=180 ;;
  *) exit 2 ;;
esac
mkdir -p "$W"; cd "$W"
python3 -B "$PRE/generate-selective.py" base "$bans" --memory 2 --depth 4 --spine 10 --width "$width" --pitch 51/50 --shape-steps 10 --grid 32
python3 -B "$PRE/bands-atomic.py" base atom
python3 -B "$PRE/add-balanced.py" atom candidate 3/2
extra=()
if [[ -n "$base_name" ]]; then
  python3 -B "$here/source/pack-delta-mask.py" unpack "$here/masks" "$base_name" raw-base.bin
  extra+=(raw-base.bin)
fi
if [[ "$name" == sharp11-terminal ]]; then
  : "${BOOK44:?pin the unchanged #44 adopted.bin}"
  python3 -B "$here/source/restrict-product.py" candidate narrowed "$BOOK44" projected.bin static 12131113121
  mv narrowed.dat candidate.dat; mv narrowed.json candidate.json
  extra+=(projected.bin)
fi
python3 -B "$here/source/pack-delta-mask.py" unpack "$here/masks" "$name" resume.bin "${extra[@]}"
python3 - "$here/masks/$name.json" <<'PY'
from pathlib import Path
from hashlib import sha256
import json,sys
d=json.load(open(sys.argv[1]))
assert sha256(Path('candidate.dat').read_bytes()).hexdigest()==d['graph_sha256']
assert sha256(Path('resume.bin').read_bytes()).hexdigest()==d['mask_sha256']
print(json.dumps(dict(name=d['name'],adopted=d['adopted'],closed=False)))
PY
