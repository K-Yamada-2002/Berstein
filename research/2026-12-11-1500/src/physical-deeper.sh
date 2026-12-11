#!/bin/bash
set -euo pipefail
D=$(cd -- "$(dirname -- "$0")" && pwd)
E=$D/replay/research/2026-12-03-w13-closed/src/audit-split-physical.mjs
name=$1; lo=$2; hi=437347324127/100000000000
cd "$D/charts/$name"
env PREFER_BALANCE=1 MIN_DEMAND=1 python3 "$D/entry-split.py" candidate.dat candidate.json 11133/12132 "$lo" "$hi" 5 projected.bin deep-entry.json yes >deep-entry.log
node "$E" candidate.dat candidate.json projected.bin deep-entry.json "$lo" "$hi" 11133/12132 >deep-entry.audit.json
