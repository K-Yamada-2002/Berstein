#!/bin/bash
set -u
name=$1;input=$2;export PAIR_STAGE=$3 PAIR_SLICE_LO=$4 PAIR_SLICE_HI=$5
ulimit -v 2400000
date -u > "$name.driver"
{ time ./pair-global-fast.bin ../rescache/state/{chart,rows,bres,lowres} "$input" < pair-live.plan > "$name.raw" 2> "$name.log"; } 2>"$name.time"
echo "$?" > "$name.status"
date -u >> "$name.driver"
