#!/bin/bash
# Finish normally or keep a cold prefix after an explicit wall-time budget.
set -u
name=$1;input=$2;export PAIR_STAGE=$3 PAIR_SLICE_LO=$4 PAIR_SLICE_HI=$5
seconds=$6
ulimit -v 2400000
date -u > "$name.driver"
{ time timeout --signal=TERM --kill-after=10s "$seconds" ./pair-global-fast.bin ../rescache/state/{chart,rows,bres,lowres} "$input" < pair-live.plan > "$name.raw" 2> "$name.log"; } 2>"$name.time"
echo "$?" > "$name.status"
date -u >> "$name.driver"
