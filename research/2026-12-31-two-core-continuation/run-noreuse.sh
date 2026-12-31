#!/bin/bash
set -u
name=$1;input=$2
ulimit -v 2400000
date -u > "$name.driver"
{ time ./pair-supp-noreuse.bin ../rescache/state/{chart,rows,bres,lowres} "$input" < pair-live.plan > "$name.raw" 2> "$name.log"; } 2> "$name.time"
echo "$?" > "$name.status"
date -u >> "$name.driver"
