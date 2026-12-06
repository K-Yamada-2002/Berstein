#!/usr/bin/env bash
set -euo pipefail
D=$(cd -- "$(dirname -- "$0")" && pwd)
S="$D/../num_20261128_2200/src"
x=$1; d=$2; cycles=$3
cd "$D/$x"
last=''
for i in $(seq "$cycles"); do
 if [ -f round.json.checkpoint.bin ];then
  cp round.json.checkpoint.bin monitor.bin
  sha=$(sha256sum monitor.bin | cut -d' ' -f1)
  if [[ "$sha" != "$last" ]]; then
   last=$sha
   date -u +%FT%TZ; printf 'snapshot %s\n' "$sha"; tail -1 round.log
   python3 -B "$S/bind.py" candidate monitor.bin "$d" 4.37338 4.373543 111332/121321 monitor-new.json
   python3 -B "$S/bind.py" candidate monitor.bin "$d" 4.373540 4.3736768 111321/121331 monitor-old.json
   python3 -B ../bind-union.py monitor.bin 4.37338 4.3736768 monitor monitor-new.json monitor-old.json
  fi
 fi
 if [ -f round.exit ];then exit 0;fi
 sleep 40
done
