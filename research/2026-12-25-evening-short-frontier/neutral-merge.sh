#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/short3211"
# All inputs must have finalized headers, not partially written pool files.
while true;do
 complete=1
 for f in neutral-pool.log neutral-shard{0..3}.log;do
  grep -q '^FINAL rows ' "$f" 2>/dev/null || complete=0
 done
 [ "$complete" = 1 ]&&break
 sleep 5
done
python - <<'PY'
from pathlib import Path
import struct,hashlib,json
files=[Path('neutral-pool.bin')]+[Path(f'neutral-shard{i}.bin')for i in range(4)]
count=0;head=None
seen={}
with open('neutral-combined.bin','wb')as out:
 for f in files:
  b=f.read_bytes();fields=struct.unpack_from('<7I',b);assert fields[0]==0x48475a31
  if head is None:head=fields[:6];out.write(struct.pack('<7I',*head,0))
  assert head==fields[:6]
  n=fields[6];at=28
  for _ in range(n):
   r,nt,nd=struct.unpack_from('<3I',b,at);start=at;at+=12
   bits=seen.get(r,0)
   for j in range(nt):
    lo,hi=struct.unpack_from('<2I',b,at);at+=8;mask=((1<<(hi-lo))-1)<<lo
    assert not bits&mask;bits|=mask
   seen[r]=bits;at+=12*nd
   assert at<=len(b)
   out.write(b[start:at]);count+=1
  assert at==len(b)
 out.seek(24);out.write(struct.pack('<I',count))
print(json.dumps(dict(blocks=count,target_atoms=sum(x.bit_count()for x in seen.values()),rows=len(seen))))
PY
HAZEL_GEOMETRY_MASK="$PWD/geometry" ../pool-audit/check chart ../pool-audit/empty.rows 16 8 neutral-combined.bin 0 > neutral-audit.txt 2> neutral-audit-summary.log
if awk '$3!=1{bad++} END{exit bad?1:0}' neutral-audit.txt;then
 ../pool-audit/import checkpoint.bin neutral-combined.bin result.rows.deletions neutral-grafted.bin 60729 81 82 2 > neutral-graft.log
 ../core neutral-grafted.bin > neutral-grafted.core.json
 HAZEL_GEOMETRY_MASK="$PWD/geometry" HAZEL_TIERED=1 HAZEL_DEMAND_TIER=1 HAZEL_REPAIR_INVALIDATION=30 HAZEL_PRIORITY=1 HAZEL_TRIM=1 HAZEL_RESTART="$PWD/neutral-grafted.bin" HAZEL_POP_LIMIT=8192 HAZEL_CHECKPOINT="$PWD/neutral-resumed-checkpoint.bin" ../focus chart rows 16 8 360 neutral-resumed.rows result.rows.deletions <<< '60729 81 82' > neutral-resumed.log 2>&1 || test "$?" = 2
else
 echo 'NOT imported: local audit failed'; exit 1
fi
date -Is
