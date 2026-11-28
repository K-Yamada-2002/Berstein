#!/usr/bin/env bash
set -euo pipefail
# Run from chart directory; never treats a finite replay as fixed-family proof.
raw=$1; name=$2; lo=$3; hi=$4; shift 4
cp "$raw" "$name.snapshot.bin"
sha256sum candidate.dat "$name.snapshot.bin" >"$name.pins"
python ../src/refilter_trim.py candidate "$name.snapshot.bin" "$lo" "$hi" "$name.candidates.json" "$@" >"$name.trim.log"
GUARD_BANS="$(cat bans)" GUARD_AUTOMATON=1 python ../src/guarded-chain.py "$lo" "$hi" "$name.chain.json" "$name.candidates.json" >"$name.chain.log"
tail -1 "$name.chain.log"
