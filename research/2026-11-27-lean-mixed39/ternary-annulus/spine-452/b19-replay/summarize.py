from datetime import datetime,timezone
import hashlib,json,os,re,sys
from pathlib import Path
scope,total=16900,10360706
source="083669d57547acfb40c0aeb1a02b257acd90ace1"
interval=["4.373473241263","4.37347684"]
mask_path=Path(sys.argv[2]); mask=mask_path.read_bytes()
stride=281*32
assert len(mask)==scope*stride and set(mask)=={0,1} and mask.count(1)==total
pins=Path(__file__).with_name("data.sha256")
hashes={n:hashlib.sha256((mask_path.parent/n).read_bytes()).hexdigest() for h,n in map(str.split,pins.read_text().splitlines())}
assert hashes=={n:h for h,n in map(str.split,pins.read_text().splitlines())}
done=bytearray(scope); receipts=[]
for p in sorted(Path(sys.argv[1]).glob('range-*.pass')):
 lo,hi=map(int,re.fullmatch(r'range-(\d+)-(\d+)',p.stem).groups())
 assert 0<=lo<hi<=scope and not any(done[lo:hi]),p
 raw=p.read_text()
 m=re.fullmatch(r'accepted through (\d+): (\d+) cells, (\d+) adopted rows, elapsed_ms=(\d+); grouped=true; memo=true\n?',raw)
 assert m,p
 g,c,r,t=map(int,m.groups())
 sl=mask[lo*stride:hi*stride]
 assert (g,r,c)==(hi-1,sl.count(1),sum(1 in sl[i:i+32] for i in range(0,len(sl),32))),p
 rawlean=p.with_suffix('.lean').read_text()
 assert rawlean.startswith(f'ready states={int(scope**0.5)} bins=281 types=32 bytes={len(mask)}\n') and rawlean.endswith(raw),p
 e=json.loads(p.with_suffix('.export').read_text().splitlines()[-1])
 assert e['passed'] and e['geometry_range']==[lo,hi] and (e['adopted_rows'],e['adopted_cells'],e['failed_cells'])==(r,c,0),p
 done[lo:hi]=b'\x01'*(hi-lo)
 receipts.append(dict(geometry_range=[lo,hi],rows=r,cells=c,lean_ms=t,
   lean_log_sha256=hashlib.sha256(rawlean.encode()).hexdigest()))
if len(sys.argv)>3:
 assert sys.argv[3]=='--queue'
 lo=0; q=[]
 while lo<scope:
  if done[lo]:lo+=1;continue
  hi=lo+1
  while hi<scope and hi-lo<64 and not done[hi]:hi+=1
  q.append((mask.count(1,lo*stride,hi*stride),lo,hi));lo=hi
 for _,a,b in sorted(q,reverse=True)[:int(sys.argv[4])]: print(a,b)
else:
 count=sum(s['rows'] for s in receipts)
 full=all(done) and count==total
 print(json.dumps(dict(source_main=source,interval=interval,lean='4.32.2',lean_revision='f3b06c705e6c85f5314019d5d3baab0fec5b580c',
   mathlib_revision='905b95818eb32af7874a58b427f50c1711a5e96c',artifact_sha256=hashes,
   full_successor_replay=full,geometry_count=sum(done),scope=scope,adopted_rows_accepted=count,adopted_rows_total=total,
   full_kernel_reduction=False,shards=receipts),indent=2))
