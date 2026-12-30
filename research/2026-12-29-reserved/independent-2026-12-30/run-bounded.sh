#!/bin/bash
set -u
name=$1;a=$2;b=$3
date -u > "$name.driver"
{ time ./shard-bounded.bin $(cat args) "$a" "$b" < alarms > "$name.raw" 2> "$name.log"; } 2> "$name.time"
echo "$?" > "$name.status"
date -u >> "$name.driver"
