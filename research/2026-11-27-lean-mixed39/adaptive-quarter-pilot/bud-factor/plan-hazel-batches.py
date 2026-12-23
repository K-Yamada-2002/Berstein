"""Make a deterministic, contiguous schedule of all nonempty row ids.
The schedule is only an index plan; it is not a table certificate.
Usage: plan-hazel-batches.py hazel-rows hazel-chart outdir [rows_per_batch] [previously-accepted.ids]
"""
import hashlib,json,sys
from pathlib import Path
rows,chart,out=map(Path,sys.argv[1:4])
size=int(sys.argv[4]) if len(sys.argv)>4 else 4096
assert 0<size<=100000
out.mkdir(exist_ok=False)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
batches=[]
data=rows.read_bytes().splitlines()
assert len(data)==1478232
all_ids=[i for i,text in enumerate(data) if text.strip()]
prior=Path(sys.argv[5]) if len(sys.argv)>5 else None
accepted=set(map(int,prior.read_text().split())) if prior else set()
assert accepted <= set(all_ids)
ids=[i for i in all_ids if i not in accepted]
for k,start in enumerate(range(0,len(ids),size)):
    batch=ids[start:start+size]
    path=out/f"{k:05d}.ids"
    path.write_text("".join(f"{i}\n" for i in batch))
    batches.append(dict(file=path.name,count=len(batch),sha256=sha(path),first=batch[0],last=batch[-1]))
(out/"plan.json").write_text(json.dumps(dict(rows_sha256=sha(rows),chart_sha256=sha(chart),
    total=len(all_ids),remaining=len(ids),prior_count=len(accepted),prior_sha256=sha(prior) if prior else None,batch_size=size,batches=batches),indent=2)+"\n")
print(f"{len(batches)} batches, {len(ids)} nonempty rows")
