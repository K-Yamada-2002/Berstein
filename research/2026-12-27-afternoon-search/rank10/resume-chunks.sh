#!/bin/sh
# Resume only an exactly contiguous complete receipt prefix.
set -eu
export LOCAL_FIRST_ONLY=1 LOCAL_WORKERS="${LOCAL_WORKERS:-6}"
python3 combine_partial.py
start=$(python3 -c "import json;print(json.load(open('combined-progress.json'))['checked'])")
stride="${LOCAL_STRIDE:-30000}"
endall=416633
while [ "$start" -lt "$endall" ]; do
 end=$((start+stride))
 [ "$end" -le "$endall" ]||end=$endall
 name="part-$start-$end"
 [ ! -e "$name.json" ] || { echo "existing $name"; exit 2; }
 echo "START $start $end $(date -Iseconds)" >> chunks.log
 LOCAL_RANGE_START=$start LOCAL_RANGE_END=$end ../local-partial ../state/chart ../state/rows ../state/bres ../state/lowres < ../length10.flags.txt > "$name.json.tmp" 2>"$name.log"
 python3 - "$name.json.tmp" "$start" "$end" <<'PY'
import json,sys
x=json.load(open(sys.argv[1]));a,b=map(int,sys.argv[2:]);assert x['partial'] and (x['range_start'],x['range_end'])==(a,b) and x['flags']==416633 and x['prefixes']==16
f=x['failed'];assert f==sorted(set(f))and all(a<=i<b for i in f)and len(f)==x['refused']
PY
 mv "$name.json.tmp" "$name.json"
 sha256sum "$name.json" "$name.log" >> chunks.sha
 echo "DONE $start $end $(date -Iseconds)" >> chunks.log
 start=$end
done
python3 combine_partial.py
