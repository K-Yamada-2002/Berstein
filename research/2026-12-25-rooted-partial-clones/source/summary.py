import json,sys
from pathlib import Path
from collections import defaultdict
from hashlib import sha256
p=Path(sys.argv[1]);r=p/'receipts'
def read(n):
 data=(r/n).read_text().splitlines()
 ans={tuple(map(int,z.split()[:2])):int(z.split()[2])for z in data}
 assert len(ans)==len(data)
 return ans
base=[read(x+'.receipt')for x in ('old','fresh','fine32','fine64')]
assert all(set(t)==set(base[0])for t in base)
passes=[{k for k,v in t.items()if v}for t in base]
assert all(a<=b for a,b in zip(passes,passes[1:]))
result={'root':93411,'old_target_count':len(base[0]),'old_counts':list(map(len,passes)), 'old_strict_gains':[[list(q)for q in sorted(b-a)]for a,b in zip(passes,passes[1:])]}
for s in (16,32):
 rr=defaultdict(list)
 for a,b in zip(open(p/'target-map.tsv'),(r/f'local-{s}.receipt').open()):
  i,j,k,l=map(int,a.split());t,u,v=map(int,b.split());assert (k,l)==(t,u);rr[i,j].append(v)
 assert set(rr)==set(base[0]) and sum(map(len,rr.values()))==7879
 ap={k for k,v in rr.items()if all(v)};yp={k for k,v in rr.items()if any(v)}
 result['clone'+str(s)]=dict(all=len(ap),any=len(yp),individual=sum(sum(v)for v in rr.values()),queries=sum(map(len,rr.values())),all_gains_old=len(ap-passes[0]),all_losses_old=len(passes[0]-ap),any_gains_old=len(yp-passes[0]),any_losses_old=len(passes[0]-yp),all_gains_fine32=len(ap-passes[2]),all_losses_fine32=len(passes[2]-ap),any_gains_fine32=len(yp-passes[2]),any_losses_fine32=len(passes[2]-yp))
print(json.dumps(result,indent=2))
