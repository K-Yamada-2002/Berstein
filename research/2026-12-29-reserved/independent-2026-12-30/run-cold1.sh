#!/bin/bash
set -u
name=shard1cold
export SHARD_RESUME_FROM=0 SHARD_RESUME_FILE=shard1-resume.txt
date -u > "$name.driver"
{ time ./shard-resume-bounded.bin $(cat args) 665782 836139 < alarms > "$name.raw" 2> "$name.log"; } 2> "$name.time"
echo "$?" > "$name.status"
date -u >> "$name.driver"
