"""Deterministic sample and row-index translation across shape refinement."""
import sys,json
from pathlib import Path
from collections import Counter
mode=sys.argv[1]
if mode=='make':
 deletions,target=sys.argv[2:]
 p=Path(target);r=json.load(open(p/'map.json'));M=r['mapping'];old=r['old_states'];new=r['new_states']
 _,W,*_=map(int,(p/'old.chart').read_text().splitlines()[0].split())
 look={i:[j for j,v in enumerate(M)if v==i]for i in range(old)}
 d=[tuple(map(int,l.split()))for l in open(deletions)]
 ids=[d[k]for k in range(0,len(d),max(1,len(d)//256))][:256]
 coarse=[];fine=[];records=[]
 for id,a in ids:
  g,k=divmod(id,W);i,j,p0=g//2//old,g//2%old,g%2
  dest=[((u*new+v)*2+p0)*W+k for u in look[i]for v in look[j]]
  coarse.append(f'{id} {a} {a+1}');fine.extend(f'{z} {a} {a+1}'for z in dest)
  records.append(dict(row=id,atom=a,fine=dest))
 (p/'coarse.in').write_text('\n'.join(coarse)+'\n');(p/'fine.in').write_text('\n'.join(fine)+'\n')
 (p/'probe-input.json').write_text(json.dumps(records,indent=2))
 print(len(coarse),len(fine),len(d))
elif mode=='summary':
 p,coarse,fine=sys.argv[2:]
 B=json.load(open(Path(p)/'probe-input.json'))
 C=[list(map(int,l.split()[:4]))for l in open(coarse)]
 F=[list(map(int,l.split()[:4]))for l in open(fine)]
 assert len(B)==len(C)
 n=0;d=Counter();changed=[];allpass=0
 for x,(i,a,b,p0) in zip(B,C):
  assert (i,a)==(x['row'],x['atom'])
  ff=F[n:n+len(x['fine'])];n+=len(ff)
  assert [z[0]for z in ff]==x['fine'] and all((u,v)==(a,b)for _,u,v,_ in ff)
  k=sum(z[3]for z in ff);m=len(ff);d[str((p0,k,m))]+=1
  if not p0 and k:changed.append(dict(row=i,atom=a,passed=k,parts=m))
  if not p0 and k==m:allpass+=1
 assert n==len(F)
 print(json.dumps(dict(counts=d,changed=changed,coarse=len(C),fine=len(F),coarse_failed=sum(not p0 for _,_,_,p0 in C),failed_coarse_any_fine_pass=len(changed),failed_coarse_all_fine_pass=allpass),indent=2))
else:raise ValueError(mode)
