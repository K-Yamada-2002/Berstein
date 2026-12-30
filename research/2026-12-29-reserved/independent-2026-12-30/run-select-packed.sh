#!/bin/bash
set -u
ulimit -v 2300000
name=$1;a=$2;b=$3;stage=$4;list=$5
export SHARD_RESUME_FROM="$stage" SHARD_RESUME_FILE="$list"
date -u > "$name.driver"
{ time ./shard-resume-packed-grid.bin $(cat args) "$a" "$b" < alarms > "$name.raw" 2> "$name.log"; } 2> "$name.time"
echo "$?" > "$name.status"
date -u >> "$name.driver"
