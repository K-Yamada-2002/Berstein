#!/usr/bin/env bash
set -u
cd /tmp/bz0415
q=$1
cd "$q"
if [[ ${RESUME-} == 1 ]];then export SCOPE_RESUME=scope.state;fi
date -u
time env PREFER_ATOMS="$PWD/pref.bin" PREFERENCE_VERIFIED=1 PREFERENCE_LIVE=1 SCOPE_THREADS="${2:-4}" SCOPE_BATCH=112 SCOPE_CHECKPOINT=scope.state SCOPE_CHECKPOINT_EVERY=30000 ../scope candidate.dat "${SEED-mask.bin}" entry.bin "${3:-600000}" closed.bin regular
s=$?; date -u; echo "status=$s"; exit "$s"
