#!/bin/bash
set -u
cd /tmp/bz0415
kind=$1; cap=$2
bin=scope
if [[ $kind == filter ]];then export MIDPOINT_PREFILTER=1;bin=scope-midpoint;fi
export PREFER_ATOMS="$PWD/x5/pref.bin" PREFERENCE_VERIFIED=1 PREFERENCE_LIVE=1 SCOPE_THREADS=1 SCOPE_BATCH=112 SCOPE_RESUME="$PWD/midfilter/input.state" SCOPE_CHECKPOINT="$PWD/midfilter/$kind.state"
time ./"$bin" x5/candidate.dat x5/mask.bin x5/entry.bin "$cap" "midfilter/$kind.bin" regular
