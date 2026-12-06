#!/usr/bin/env bash
# Recover a provisional numerical checkpoint. This is not a proof replay.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
old="$repo/research/2026-12-01-evening-numerical"
tools="$old/source"
: "${PRE:?set PRE to the pinned #44 source directory (the c6f7a08 main checkout)}"
name=$1; w=$(realpath -m "$2"); mkdir -p "$w"
case "$name" in
 widened-bridge)
   PRE="$PRE" bash "$old/restore.sh" bridge-terminal "$w"
   cd "$w"
   cp resume.bin first-read.bin
   python3 -c 'from pathlib import Path; n=Path("resume.bin").stat().st_size; [Path(f).write_bytes(bytes(n)) for f in ("actual-lost.bin","lower-demand.bin","middle-demand.bin")]'
   python3 -B "$tools/widen.py"
   python3 -B "$tools/pack-delta-mask.py" unpack "$here/masks" "$name" validated.bin wide-seed.bin
   graph=wide.dat
   ;;
 sharp11-two-more)
   : "${BOOK44:?set BOOK44 to the independently unpacked old adopted.bin}"
   PRE="$PRE" BOOK44="$BOOK44" bash "$old/restore.sh" sharp11-terminal "$w"
   cd "$w"
   python3 -B "$tools/pack-delta-mask.py" unpack "$here/masks" "$name" validated.bin resume.bin
   graph=candidate.dat
   ;;
 middle3-visible|middle13-visible|middle3-terminal|middle13-terminal)
   cd "$w"
   width=180; b=131,31323,32313
   if [[ "$name" = middle13-* ]]; then
      width=105; b=131,32312,21323,31322,22313,31323,32313,313211,112313,313212,212313,33132,23133
   fi
   python3 -B "$PRE/generate-selective.py" base "$b" --memory 2 --depth 4 --spine 10 --width "$width" --pitch 51/50 --shape-steps 10 --grid 32
   python3 -B "$PRE/bands-atomic.py" base atom
   python3 -B "$PRE/add-balanced.py" atom candidate 3/2
   if [[ "$name" = *-terminal ]]; then
     python3 -B "$tools/pack-delta-mask.py" unpack "$here/masks" "${name%-terminal}-visible" visible-base.bin
     python3 -B "$tools/pack-delta-mask.py" unpack "$here/masks" "$name" validated.bin visible-base.bin
   else
     python3 -B "$tools/pack-delta-mask.py" unpack "$here/masks" "$name" validated.bin
   fi
   graph=candidate.dat
   ;;
 *) exit 2 ;;
esac
python3 - "$here/masks/$name.json" "$graph" <<'PY'
import hashlib,json,sys
from pathlib import Path
m=json.load(open(sys.argv[1]))
assert hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest()==m["graph_sha256"]
D=Path("validated.bin").read_bytes()
assert hashlib.sha256(D).hexdigest()==m["mask_sha256"] and D.count(1)==m["adopted"]
print(m["status"],m["adopted"])
PY
