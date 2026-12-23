from pathlib import Path
import sys,json,hashlib
p=Path(sys.argv[1])
def read(n):return json.loads((p/n).read_text())
def lines(n):return [[int(x) for x in a.split()] for a in (p/n).read_text().splitlines()]
old=lines("petal-rows-old.log");new=lines("petal-rows-new.log")
assert len(old)==len(new)==6400 and [a[:3] for a in old]==[b[:3]for b in new]
resc=[a[0]for a,b in zip(old,new)if not a[3]and b[3]]
reg=[a[0]for a,b in zip(old,new)if a[3]and not b[3]]
fine=lines("petal-rescued-old-fine.log")
assert [a[0]for a in fine]==resc
res=dict(
 petal_rows_sha256=hashlib.sha256((p/'petal.rows').read_bytes()).hexdigest(),
 positive_control=dict(old=read('petal-old.json'),conditioned=read('petal-new.json')),
 coarse=dict(old_failed=sum(not a[3]for a in old),new_failed=sum(not a[3]for a in new),rescued=resc,regressions=reg,
            rescued_old_finer_failed=[a[0]for a in fine if not a[3]]),
 old_exclusions={n:{m:lines(n+'-'+m+'.log')[0]for m in('old','new')}for n in('spur','mix','hazel')})
assert res['positive_control']['old']['failures']==res['positive_control']['conditioned']['failures']==0
assert len(resc)==58 and not reg and len(res['coarse']['rescued_old_finer_failed'])==11
assert all(not a[3]for v in res['old_exclusions'].values()for a in v.values())
print(json.dumps(res,indent=2))
