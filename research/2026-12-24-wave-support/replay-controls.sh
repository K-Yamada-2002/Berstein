#!/usr/bin/env bash
set -euo pipefail
repo=$(realpath "$1")
out=$(realpath -m "$2")
here=$(dirname "$(realpath "$0")")
mkdir -p "$out/generator" "$out/controls"
cp "$here/source"/make_*.py "$out/generator/"
cp -r "$here/source/baseline" "$out/generator/"
(cd "$out/generator"; export BERSTEIN_REPO="$repo"; for step in prefer local hint resume gc filtered global chunked conditioned; do python3 -B make_$step.py; done)
g++ -O3 -std=c++17 "$out/generator/chunk.cpp" -o "$out/chunk"
g++ -O3 -std=c++17 "$out/generator/condition.cpp" -o "$out/condition"
g++ -O3 -std=c++17 "$repo/research/2026-12-20-width/verify.cpp" -o "$out/verify"
cp "$repo/research/2026-12-20-width/verify.cpp" "$out/independent_conditioned.cpp"
patch -s "$out/independent_conditioned.cpp" <"$here/source/verify_conditioned.patch"
cp "$here/source/probe_blocks.cpp" "$out/generator/"
g++ -O3 -std=c++17 "$out/generator/probe_blocks.cpp" -o "$out/probe-blocks"
python3 - "$repo" "$out" <<'PY'
import json,lzma,sys,hashlib
from pathlib import Path
repo,out=map(Path,sys.argv[1:]);d=repo/'research/2026-12-20-width'
sys.path.insert(0,str(d));from chart import Chart
for name in ['bud','petal']:
 cfg=json.loads((d/(name+'.json')).read_text());p=out/'controls'/name;p.mkdir(exist_ok=True)
 c=Chart(tuple(cfg['bans']),cfg['width'],cfg['grid'],cfg['scale'],memory=cfg['memory'],group=cfg['group'])
 c.write(p/'chart',cfg['ratio_parts'])
 (p/'rows').write_bytes(lzma.decompress((d/(name+'.txt.xz')).read_bytes()))
 receipt=json.loads((d/(name+'-check.json')).read_text())[name]
 for filename,key in [('chart','chart_sha256'),('rows','rows_sha256')]:
  assert hashlib.sha256((p/filename).read_bytes()).hexdigest()==receipt[key]
 if name=='petal':c.write(p/'chart4',4)
PY
for pair in 'bud 1593' 'petal 1036'; do
 read name row <<<"$pair";p="$out/controls/$name"
 for mode in 0 1 2; do
  printf '%s 2 33\n' "$row" | BERSTEIN_PRIORITY=$mode BERSTEIN_GC_EVERY=32768 "$out/chunk" "$p/chart" "$p/rows" 16 5 150 "$p/mode$mode.rows" >"$p/mode$mode.log"
  "$out/verify" "$p/chart" "$p/mode$mode.rows" 16 5 >"$p/mode$mode.json"
 done
 printf '%s 2 33\n' "$row" | BERSTEIN_PRIORITY=1 BERSTEIN_CHUNK=8 "$out/chunk" "$p/chart" "$p/rows" 16 5 150 "$p/chunk8.rows" >"$p/chunk8.log"
 "$out/verify" "$p/chart" "$p/chunk8.rows" 16 5 >"$p/chunk8.json"
 for mode in mode0 mode1 mode2 chunk8; do
  diff "$p/$mode.json" "$here/receipts/$name-$mode.json"
 done
done
p="$out/controls/petal"
printf '466 1 4\n466 6 32\n466 33 35\n' >"$p/root466"
status=0
BERSTEIN_CONDITIONED=1 BERSTEIN_CHUNK=8 BERSTEIN_PRIORITY=0 BERSTEIN_MAX_POPS=1 BERSTEIN_ACTIVE_STATE="$p/466.state" "$out/condition" "$p/chart4" "$p/rows" 2 5 60 "$p/466.rows" <"$p/root466" >"$p/466.log" || status=$?
# One pop only; intended active checkpoint rather than a closed table.
test "$status" = 2
python3 -B "$here/source/probe_blocks.py" "$p/466.state" >"$p/466.blocks"
diff "$p/466.blocks" "$here/receipts/petal-466.blocks"
"$out/probe-blocks" "$p/chart4" "$p/rows" 2 5 <"$p/466.blocks" >"$p/466-block-replay.json"
diff "$p/466-block-replay.json" "$here/receipts/petal-466-block-replay.json"
