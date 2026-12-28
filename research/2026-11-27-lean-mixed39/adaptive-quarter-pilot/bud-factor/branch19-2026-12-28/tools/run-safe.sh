#!/bin/bash
set -euo pipefail
B=(0-100000 100000-200000 $(for a in $(seq 200000 20000 380000);do echo "$a-$((a+20000))";done) 400000-403643)
files=();for b in "${B[@]}";do files+=("rank07-$b.trace.zst");done
python3 - "${B[@]}" <<'PY'
from pathlib import Path
import sys,json
allid=[int(x) for x in Path('rank07.ids').read_text().splitlines()];seen=[];strict=set();bad=set()
for b in sys.argv[1:]:
 ids=[int(x) for x in Path(f'rank07-{b}.ids').read_text().splitlines()]
 a,e=map(int,b.split('-'));assert ids==allid[a:e]
 seen+=ids
 d=Path('r7safe')/f'rank07-{b}'
 ss=set(map(int,Path(str(d)+'.strict-rows').read_text().splitlines()));bb=set(map(int,Path(str(d)+'.unprotected-rows').read_text().splitlines()))
 assert bb<=ss<=set(ids);strict|=ss;bad|=bb
assert seen==allid and len(allid)==403643
for name,x in [('clear',set(allid)-strict),('bank',strict-bad),('repair',bad)]:
 Path('r7safe/rank07.'+name+'.ids').write_text(''.join(f'{i}\n' for i in sorted(x)))
 print(name,len(x))
PY
for m in clear bank;do
 fifo=r7safe/$m.fifo;mkfifo "$fifo";trap 'rm -f "$fifo"' EXIT
 if [ "$m" = clear ];then
  ./flag-only-native ../rank127/run/full-flags.txt "$fifo" "r7safe/rank07.$m.ids" >"r7safe/rank07.$m.lean.log" 2>&1 &
 else
  ./hybrid-only-native ../rank127/run/full-flags.txt protected-bank.txt "$fifo" "r7safe/rank07.$m.ids" >"r7safe/rank07.$m.lean.log" 2>&1 &
 fi
 pid=$!;set +e;zstd -dc "${files[@]}" >"$fifo";a=$?;wait "$pid";b=$?;set -e
 echo "$a $b" >"r7safe/rank07.$m.exit";[ "$a $b" = "0 0" ];rm "$fifo";trap - EXIT
 tail -1 "r7safe/rank07.$m.lean.log"
done
