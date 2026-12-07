from hashlib import file_digest
from pathlib import Path
import base64,gzip,json,sys
import numpy as np
W=Path(sys.argv[1]); recent=Path(sys.argv[2]); stage=Path(sys.argv[3])
c=json.loads((stage/'receipts/transfer.json').read_text())
m=np.memmap(W/'affected.bin',dtype=np.uint8,mode='r').reshape(18496,281*32)
a=np.memmap(W/'adopted.bin',dtype=np.uint8,mode='r')
assert a.size==m.size and np.count_nonzero(a)==11052326
G=np.concatenate([np.zeros(1,dtype=np.int64),np.cumsum(np.count_nonzero(m,axis=1))])
assert c['exact_partition'] and c['changed_parent_rows']==int(G[-1])==2487354 and c['unchanged_parent_rows']==8564972
def read(p):
 z=[]
 for l in p.read_text().splitlines():
  if l.startswith('{') and l.endswith('}'):z.append(json.loads(l))
 return z
before=recent/'stock-touched-restart.log'
J=read(before);S=10362
assert J and [q['geometry_finished']for q in J]==list(range(10,S,11)) and all(q['failures']==0 and q['rows']==int(G[q['geometry_finished']+1]) for q in J)
def digest(p):return file_digest(p.open('rb'),'sha256').hexdigest()
pieces=[dict(geometry_range=[0,S],adopted_rows=int(G[S]),failed_cells=0,passed=True,
             receipt_type='completed_prefix_before_cloud_pause',progress_log_sha256=digest(before))]
for l,h in ((10362,12600),(12600,14800),(14800,16650),(16650,18496)):
 f=recent/f'stock-suffix-{l}.log'
 Z=read(f)if f.exists()else []
 if not Z or not Z[-1].get('passed'):
  print('Awaiting a terminal receipt for',l,h);sys.exit(3)
 v=Z[-1]
 assert v['geometry_range']==[l,h] and v['failed_cells']==0 and v['adopted_rows']==int(G[h]-G[l])
 pieces.append(v)
assert sum(x['adopted_rows']for x in pieces)==c['changed_parent_rows']
(stage/'receipts/stock-prepause-progress.jsonl.gz.b64').write_bytes(base64.b64encode(gzip.compress(before.read_bytes(),mtime=0))+b'\n')
(stock_mat,stock_probe,stock_graph)=(digest(W/'adopted.bin'),digest(W/'affected.bin'),digest(W/'candidate.dat'))
v=dict(passed=True,sizes=[18496,11052326],input_sha256=stock_graph,mask_sha256=stock_mat,
      parent_probe_sha256=stock_probe,portable_rows=8564972,direct_rows=2487354,
      stock=dict(passed=True,complete_geometry_range=[0,18496],adopted_rows=2487354,pieces=pieces))
(stage/'verification.json').write_text(json.dumps(v,indent=2)+'\n')
print(json.dumps(v))
