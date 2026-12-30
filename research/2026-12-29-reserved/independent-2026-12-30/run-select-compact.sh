#!/bin/bash
set -u
name=$1;a=$2;b=$3;stage=$4;list=$5
export SHARD_RESUME_FROM="$stage" SHARD_RESUME_FILE="$list"
date -u > "$name.driver"
{ time ./shard-resume-compact-grid.bin $(cat args) "$a" "$b" < alarms > "$name.raw" 2> "$name.log"; } 2> "$name.time"
echo "$?" > "$name.status"
date -u >> "$name.driver"
