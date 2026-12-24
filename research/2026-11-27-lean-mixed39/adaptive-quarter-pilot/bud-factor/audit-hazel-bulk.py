#!/usr/bin/env python3
"""Independent receipt/ID census for one fixed replay build. It does not
recheck the deleted traces; regenerate them with the recorded inputs
and run the checker to independently reproduce acceptance."""
import argparse,hashlib,json,re
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('build',type=Path);p.add_argument('plan',type=Path);p.add_argument('run',type=Path)
p.add_argument('output',type=Path);p.add_argument('--native',type=Path);p.add_argument('--emitter',type=Path);p.add_argument('--original',type=Path);p.add_argument('--lean',type=Path)
a=p.parse_args()
def sha(f):
 h=hashlib.sha256()
 with f.open('rb')as s:
  for b in iter(lambda:s.read(1<<20),b''):h.update(b)
 return h.hexdigest()
rec=json.loads((a.plan/'plan.json').read_text())
assert sha(a.build/'hazel-rows')==rec['rows_sha256']
assert sha(a.build/'hazel-chart')==rec['chart_sha256']
expected=[i for i,x in enumerate((a.build/'hazel-rows').read_bytes().splitlines())if x.strip()]
assert len(expected)==rec['total']==1478232
manifest=a.run/'checker-build.sha256';mh=sha(manifest)
special={'native-executable':a.native,'emitter-executable':a.emitter,'original-executable':a.original,'lean-executable':a.lean}
for line in manifest.read_text().splitlines():
 digest,path=line.split('  ',1)
 f=special[path]if path in special else a.build/path
 if f is not None: assert sha(f)==digest,(path,'build digest mismatch')
a.output.mkdir(exist_ok=True,parents=True)
seen=set();allrecords=[];planned=set();counts={'rows':0,'boxes':0,'donors':0,'leaves':0,'splits':0}
for batch in rec['batches']:
 bfile=a.plan/batch['file'];bid=Path(batch['file']).stem
 assert sha(bfile)==batch['sha256']
 target=list(map(int,bfile.read_text().split()));assert target==sorted(set(target)) and len(target)==batch['count']
 assert not planned.intersection(target);planned.update(target)
 batchset=set(target)
 d=a.run/bid
 if not d.exists():continue
 for rf in sorted(d.glob('*.receipt.json')):
  r=json.loads(rf.read_text());stem=rf.name.replace('.receipt.json','')
  idf=d/(stem+'.ids');log=d/(stem+'.lean.txt')
  assert r['status']=='accepted-selected' and r['checker_build_manifest_sha256']==mh
  assert r['rows_sha256']==rec['rows_sha256']and r['chart_sha256']==rec['chart_sha256']
  assert sha(idf)==r['ids_sha256'] and sha(log)==r['receipt_sha256']
  ids=list(map(int,idf.read_text().split()))
  assert ids==sorted(set(ids)) and ids and len(ids)==r['count'] and [ids[0],ids[-1]]==[r['first'],r['last']]
  assert set(ids)<=batchset and not seen.intersection(ids)
  req=d/(stem.rsplit('-',1)[0]+'.requested.ids')
  request=list(map(int,req.read_text().split()));assert set(ids)<=set(request)<=batchset
  text=log.read_text()
  m=re.search(r'selected-cached: \{ rows := (\d+), boxes := (\d+), donors := (\d+), leaves := (\d+), splits := (\d+) \}',text)
  assert m and [int(m[i])for i in range(1,6)]==[r['count'],r['boxes'],r['donors'],r['leaves'],r['splits']]
  assert re.fullmatch('[0-9a-f]{64}',r['trace_sha256'])
  seen.update(ids)
  counts['rows']+=r['count']
  for k in ('boxes','donors','leaves','splits'):counts[k]+=r[k]
  genlog=d/(stem.rsplit('-',1)[0]+'.emitter.txt')
  allrecords.append(dict(batch=bid,receipt=r,ids=ids,requested_ids=request,lean_output=text,emitter_output=genlog.read_text(),mode=(d/(stem+'.emitter-mode.txt')).read_text().strip()))
assert planned==set(expected)
accepted=sorted(seen);missing=sorted(planned-seen)
for path,ids in [('accepted.ids',accepted),('remaining.ids',missing)]:
 (a.output/path).write_text(''.join(f'{i}\n'for i in ids))
with (a.output/'receipts.jsonl').open('w')as f:
 for r in allrecords:f.write(json.dumps(r,separators=(',',':'))+'\n')
summary=dict(complete=not missing,accepted=len(accepted),remaining=len(missing),total=len(expected),receipt_count=len(allrecords),counts=counts,
 accepted_sha256=sha(a.output/'accepted.ids'),remaining_sha256=sha(a.output/'remaining.ids'),receipts_sha256=sha(a.output/'receipts.jsonl'),
 rows_sha256=rec['rows_sha256'],chart_sha256=rec['chart_sha256'],checker_build_manifest_sha256=mh)
(a.output/'audit-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
