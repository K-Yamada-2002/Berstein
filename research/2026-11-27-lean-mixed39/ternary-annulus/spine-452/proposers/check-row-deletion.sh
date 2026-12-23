#!/bin/bash
set -euo pipefail
D=$1 A=$2 case=$3 F=$4
T=$(mktemp -d "$D/row-control.XXXXXX")
trap 'rm -rf "$T"' EXIT
mkdir "$T/tape"
g=$(python3 - "$F/adopted.bin" "$T/erased.bin" <<'PY'
import sys
x=bytearray(open(sys.argv[1],'rb').read());i=x.index(1);x[i]=0
open(sys.argv[2],'wb').write(x)
print(i//(281*32))
PY
)
"$D/export_graph_two_sided" "$F/candidate.dat" "$F/adopted.bin" "$T/tape" "$g" "$((g+1))" > "$T/export"
printf '%d %d %s\nquit\n' "$g" "$((g+1))" "$T/tape" | "$D/lean-runner" --run "$A/MemoStream.lean" "$F/candidate.dat" "$F/adopted.bin"
set +e
printf '%d %d %s\nquit\n' "$g" "$((g+1))" "$T/tape" | "$D/lean-runner" --run "$A/MemoStream.lean" "$F/candidate.dat" "$T/erased.bin" > "$T/negative" 2>&1
code=$?
set -e
test "$code" != 0
grep -F "rejected geometry $g" "$T/negative"
printf '%s unchanged tape accepted on frozen input, rejected after erasing the first required adopted row of geometry %d.\n' "$case" "$g"
