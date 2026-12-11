#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
date -u +%FT%TZ >deliver/receipt-utc.txt
python3 new/collect-results.py
python3 new/summarize-local42.py >deliver/receipts/local42.jsonl
for f in local42/binary-{fine,d5}/stock.jsonl;do n=$(basename "$(dirname "$f")");cp "$f" "deliver/receipts/$n.stock.jsonl";done
for f in local-receipts/rare-stock-probe.json;do if [[ -s "$f" ]];then cp "$f" deliver/receipts/;fi;done
python3 - <<'PY'
from pathlib import Path
import json
p=Path('local42/131-mid/alternates-4.22')
out=[]
for d in sorted(p.iterdir()):
 if not d.is_dir():continue
 rec=json.loads((d/'entry.json').read_text())['chain'][0]
 j=[json.loads(x)for x in (d/'scope.jsonl').read_text().splitlines()]
 out.append(dict(physical=rec,code=int((d/'exit').read_text()),last=j[-2:]))
Path('deliver/receipts/131-alternate-entries.json').write_text(json.dumps(out,indent=2)+'\n')
PY
{
 cat <<'MD'
# Run disposition

No new continuous interval, classical gap or component endpoint was
proved, and no main/registry/figure or Lean file was changed. The
existing certified left reach remains 4.3734732412620088787….
Each physical-entry success is separate from the successor proof.
The read-only upstream pin is unchanged.

Exit 1 is a demand failure under the tested seed, 3 is a budget cap
with unresolved rows, 124 is a wall cap, and 137 is a process kill
under the shared execution limits. A dash means there is no reached
and unset count from a completed scope. The runtime settings do not
make this a proving checker.
MD
 python3 new/result-table.py
 cat <<'MD'

## Diagnostics near 4.2

One fixed rival recovers finite points inside windows proved absent
from the no-extra-3 model. This is a comparison of marked languages,
not a full spectrum gap test. The binary depth-4 finder removed all
337,920 candidate atoms in eight rounds. The separate stock trace
replays the initial rounds only unless its receipt reaches a completed
empty mask; later exact checks are more expensive. The matched
depth-5 atlas accepts the 4.2025 collar geometry, but exact stock
rejects its four demanded atoms at geometry 8, bin 18 on the full
candidate bitmap. Do not infer that a clean binary chart cannot have
an interval in another atlas.

For 131 alone, exact guarded physical windows above the bulk ceiling
are possible. At 4.22 there were 1,427 physically matched entries
in 83 geometries; seven representative inputs independently checked
the same window. Two near-instant root exclusions were replayed with
unmodified stock (including their preceding lost rows); the other
five still had pending descendants at 15,000 checks. None gives an
interval. The local 4.2 log compares two ratio pitches only where both
have the same language, mark and physical window; wall caps are not
apples-to-apples exclusion depths.

Next: prioritize the predecessor-sensitive chart and its restored
short transition; do not restart the old primary or the late-cascading
union quotient from a blind initial mask. Explore a different robust
chart around 4.22 if the clean narrower predecessor run remains open.
MD
} >deliver/results.md
