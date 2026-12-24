"""Audit the packaged actual replay receipts and exact ID partition.
This does not regenerate or recheck the traces; use replay-hazel-bulk.py
and the pinned checker source to repeat the actual executions."""
from pathlib import Path
import json,lzma,hashlib,re
p=Path(__file__).resolve().parent
summary=json.loads((p/'audit-summary.json').read_text());plan=json.loads((p/'plan.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
index=json.loads((p/'receipt-index.json').read_text())
raw=b'';records=[];expected=[]
for s in index:
 data=(p/s['file']).read_bytes();assert sha(data)==s['sha256']
 u=lzma.decompress(data);assert sha(u)==s['raw_sha256']
 raw+=u;l=[json.loads(x)for x in u.splitlines()];assert len(l)==s['records'] and sum(r['receipt']['count']for r in l)==s['rows']
 records.extend(l)
assert sha(raw)==summary['receipts_sha256']
assert len(records)==summary['receipt_count']==len(plan['batches'])==181
mh=sha((p/'checker-build.sha256').read_bytes());assert mh==summary['checker_build_manifest_sha256']
# In this completed run every batch passed the first tight16 attempt;
# the actual requested and accepted IDs coincide with the plan.
seen=set();bybatch={};counts=dict(rows=0,boxes=0,donors=0,leaves=0,splits=0)
for r in records:
 x=r['receipt'];ids=r['ids'];requested=r['requested_ids']
 assert ids==sorted(set(ids))==requested
 assert r['batch'] not in bybatch and not seen.intersection(ids)
 seen.update(ids);bybatch[r['batch']]=(x,ids)
 idbytes=''.join(f'{i}\n'for i in ids).encode()
 assert sha(idbytes)==x['ids_sha256'] and len(ids)==x['count']
 assert x['rows_sha256']==summary['rows_sha256'] and x['chart_sha256']==summary['chart_sha256']
 assert x['checker_build_manifest_sha256']==mh and x['execution']=='native-exe' and x['shape_parts']==16
 assert re.fullmatch('[0-9a-f]{64}',x['trace_sha256'])
 assert sha(r['lean_output'].encode())==x['receipt_sha256']
 m=re.search(r'selected-cached: \{ rows := (\d+), boxes := (\d+), donors := (\d+), leaves := (\d+), splits := (\d+) \}',r['lean_output'])
 assert m and [int(m[i])for i in range(1,6)]==[x['count'],x['boxes'],x['donors'],x['leaves'],x['splits']]
 assert x['status']=='accepted-selected'
 for k in counts:
  counts[k]+= x['count']if k=='rows'else x[k]
for entry in plan['batches']:
 key=Path(entry['file']).stem;x,ids=bybatch[key]
 assert x['ids_sha256']==entry['sha256']and x['count']==entry['count'] and (x['first'],x['last'])==(entry['first'],entry['last'])
 expected.extend(ids)
accepted=lzma.decompress((p/'accepted.ids.xz').read_bytes())
assert sha(accepted)==summary['accepted_sha256']
actual=list(map(int,accepted.splitlines()))
assert actual==sorted(seen)==expected==list(range(1478232))
assert counts==summary['counts'] and summary['complete'] and summary['remaining']==0
print('All 181 actual accepted receipt partitions, 1,478,232 distinct rows and counts match.')
print(json.dumps(counts,indent=2))
