"""Exact ID partition of actual completed direct/hybrid covering rows.
Bank and long-hybrid acceptance still depends on the chosen protected
future; this is local covering, not a global interval proof."""
from pathlib import Path
import json,re,hashlib
p=Path(__file__).resolve().parent
def sha(f):
 with (p/f).open('rb')as h:return hashlib.file_digest(h,'sha256').hexdigest()
def run(ref,parts):
 ids=[];receipts=[]
 for f,l,n,marker in parts:
  a=list(map(int,(p/f).read_text().splitlines()))
  assert len(a)==n
  last=(p/l).read_text().splitlines()[-1];assert marker in last,(l,last,marker)
  ids+=a;receipts.append(dict(ids=f,log=l,rows=n,receipt=last,ids_sha256=sha(f),log_sha256=sha(l)))
 wanted=list(map(int,(p/ref).read_text().splitlines()))
 assert sorted(ids)==wanted and len(ids)==len(set(ids))==len(wanted)
 return dict(source_id_file=ref,source_sha256=sha(ref),rows=len(wanted),exact_partition=True,batches=receipts)
r1=run('rank01-prefix65000.ids',[
 ('rank01-direct-merged16.ids','rank01-direct-merged16.direct-lean.log',64985,'direct rank 1 selected-cached: { rows := 64985'),
 ('rank01-hybrid-repair-16.ids','rank01-hybrid-repair-16.lean.log',5,'hybrid rank 1 selected: { rows := 5'),
 ('rank01-hybrid-long16.ids','rank01-hybrid-long16.lean.log',10,'long hybrid rank 1 selected: { rows := 10')])
# rank9 original full list is copied from previous full actual replay.
r9=run('rank09-full.ids',[
 ('rank09-direct.good.ids','rank09-flag-only.log',101331,'flag-only: 101331 selected rows of 101444'),
 ('rank09-repair-mixed.ids','rank09-repair-mixed.direct-lean.log',106,'direct rank 9 selected-cached: { rows := 106'),
 ('rank09-hybrid-repair-16.ids','rank09-hybrid-repair-16.lean.log',5,'hybrid rank 9 selected: { rows := 5'),
 ('rank09-hybrid-long16.ids','rank09-hybrid-long16.lean.log',2,'long hybrid rank 9 selected: { rows := 2')])
out=dict(scope='complete selected rank1 and full rank9 local cover partitions; no global path theorem',rank1=r1,rank9=r9)
(p/'rank01-rank09-direct-partition.json').write_text(json.dumps(out,indent=2)+'\n')
print(r1['rows'],r9['rows'],r1['exact_partition'],r9['exact_partition'])
