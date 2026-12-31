#!/bin/bash
set -u
name=$1;a=$2;b=$3
ulimit -v 2450000
if [ $# -ge 5 ];then export PAIR_RESUME_FROM=$4 PAIR_RESUME_FILE=$5;fi
date -u > "$name.driver"
{ time ./pair-positive.bin ../rescache/state/{chart,rows,bres,lowres} "$a" "$b" < pair-live.plan > "$name.raw" 2> "$name.log"; } 2> "$name.time"
echo "$?" > "$name.status"
date -u >> "$name.driver"
