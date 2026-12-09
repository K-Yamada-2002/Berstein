#!/bin/bash
set -euo pipefail
d=/tmp/ber-dec9-1500; p=$BER_WORK/berstein_work/numeric_20261207_2200; q=$BER_WORK/berstein_work/numeric_20261208_1500
cd "$d/$1"; b=$2; k=$3; [ -s "$b" ];mkdir -p "$k"; mapfile -t lh < endpoints; lo=${lh[0]}; hi=${lh[1]}
python - "$lo" "$hi" <<'PY'
from fractions import Fraction as F
import json,sys
L,H=map(F,sys.argv[1:]);g=F(json.load(open('guard.json'))['exact_range'][1]);assert g<L and H>F('4.3734732412620088787063342111')
PY
node "$q/audit-marked-general.mjs" marked.json > "$k/guard.json"; cmp guard.json "$k/guard.json"
node "$p/main/research/2026-12-03-w13-closed/src/audit-split-physical.mjs" candidate.dat candidate.json "$b" entry.json "$lo" "$hi" 11133/12132 > "$k/physical.json"
sha256sum candidate.dat candidate.json "$b" entry.json marked.json guard.json > "$k/inputs.sha256"
N=$(awk 'NR==1{print $2*$2}' candidate.dat); ids=()
for j in 0 1;do
 "$d/stock" candidate.dat "$b" $((N*j/2)) $((N*(j+1)/2)) "$b" > "$k/$j.out" 2> "$k/$j.err" & ids+=("$!")
done
bad=0;for id in "${ids[@]}";do wait "$id"||bad=1;done
python - "$k" "$N" "$b" "$bad" <<'PY'
from pathlib import Path
from hashlib import file_digest
import json,sys
k,n,b,bad=sys.argv[1:];n,bad=map(int,[n,bad]);p=Path(k);B=Path(b).read_bytes();assert set(B)<={0,1}
o=[json.loads((p/f'{i}.out').read_text().splitlines()[-1])for i in range(2)]
ok=(not bad and all(t['passed'] and not t['failed_cells'] and t['geometry_range']==[n*i//2,n*(i+1)//2]for i,t in enumerate(o)) and sum(t['adopted_rows']for t in o)==B.count(1))
out=dict(passed=ok,geometry=n,rows=B.count(1),shards=o,candidate_sha=file_digest(open('candidate.dat','rb'),'sha256').hexdigest(),mask_sha=file_digest(open(b,'rb'),'sha256').hexdigest())
(p/'receipt.json').write_text(json.dumps(out,indent=2)+'\n');assert ok
PY
date -u +%FT%TZ > "$k/pass.utc"
