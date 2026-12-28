"""Exact direct-donation flag screen on already accepted first trees.
This is a new alternative to testing *every* possible inverse parent:
inspect the actual selected proof trees first. A row reported clear has
no fired flag in any donation; this is an independent diagnostic, not a
replacement for the Lean safe-donor soundness checker."""
from pathlib import Path
from collections import defaultdict,Counter
import subprocess,json,sys
root=Path(__file__).resolve().parent.parent
N,W,D=42,419,208
chart=root/'rank127/state/chart';flags=root/'rank127/run/full-flags.txt'
ls=chart.read_text().splitlines();adj=[list(map(int,l.split()))[:3]for l in ls[1:N+1]]
flagrows=defaultdict(list)
with flags.open()as f:
 next(f)
 for line in f:
  i,z,b,s,o,w=line.split();i,z,b,s,o=map(int,(i,z,b,s,o));w=''if w=='-'else w
  flagrows[i].append((z,b,s,o,w))
protected={}
for phase in (1,2,3):
 for l in (root/f'restored/data19/protect-phase{phase}-jobs.txt').open():
  i,z,n,*a=l.split();i,z,n=map(int,(i,z,n))
  assert len(a)==2*n
  protected[i,z]={(int(a[2*j]),a[2*j+1])for j in range(n)}
# Cached incoming prefix signatures; source state is the actual (possibly
# restricted) parent state, not an unverified reconstructed context.
from functools import lru_cache
@lru_cache(maxsize=200000)
def prefix_state(src,w):
 s=src
 for d in w:
  s=adj[s][int(d)-1]
  assert s>=0
 return s
def fire(src,w,s,o,mark):
 return s==0 or (s<len(w) and w[-s:]==mark[:s] and prefix_state(src,w[:-s])==o)
def run(path,out):
 proc=subprocess.Popen(['zstd','-dc',str(path)],stdout=subprocess.PIPE) if path.suffix=='.zst' else None
 f=proc.stdout if proc else open(path,'rb')
 rows=donors=strict_bad=unprotected_bad=0;strict_ids=[];unprotected_ids=[];strict_fires=0;unprotected_fires=0;cells=Counter(); unprotected_cells=defaultdict(set); blocked=set()
 row=None;bad=False;ubad=False
 def done():
  if row is None:return
  if bad:strict_ids.append(row)
  if ubad:unprotected_ids.append(row)
 for line in f:
  if line.startswith(b'R '):
   done();row=int(line.split()[1]);g=row//W;sg=g%2;srcL,srcR=divmod(g//2,N);bad=ubad=False;rows+=1
  elif line.startswith(b'D '):
   a=line.decode().split();assert len(a)==11
   w,v=(''if a[1]=='-'else a[1]),(''if a[2]=='-'else a[2])
   i,j,k0,k1,lo,hi=map(int,a[3:9]);parity=(sg+len(w)+len(v))%2
   donors+=1;dbad=dubad=False
   for k in range(k0,k1+1):
    sw=k>=0;ci,cj=(j,i)if sw else(i,j)
    ck=-1-k if sw else k
    assert -W<=ck<0
    id=((ci*N+cj)*2+parity+1)*W+ck
    fl=flagrows.get(id)
    if not fl:continue
    flip=(len(w)%2)^(sw and parity)
    l,h=(D-hi,D-lo)if flip else(lo,hi)
    for z,b,s,o,mark in fl:
     if not l<=z<h:continue
     side=b^sw;src,word=(srcR,v)if side else(srcL,w)
     if fire(src,word,s,o,mark):
      dbad=True;strict_fires+=1;cells[id,z]+=1
      if not mark or (b,mark[s:])not in protected.get((id,z),()):
       dubad=True;unprotected_fires+=1
       if not mark:blocked.add((id,z))
       else:unprotected_cells[id,z].add((b,mark[s:]))
   if dbad:strict_bad+=1;bad=True
   if dubad:unprotected_bad+=1;ubad=True
 done()
 f.close()
 if proc:assert proc.wait()==0
 out=Path(out)
 Path(str(out)+'.strict-rows').write_text(''.join(f'{x}\n'for x in strict_ids))
 Path(str(out)+'.extra-jobs').write_text(''.join(f'{i} {z} {len(ps)} '+ ' '.join(f'{b} {w}' for b,w in sorted(ps))+'\n' for (i,z),ps in sorted(unprotected_cells.items()) if (i,z) not in blocked));Path(str(out)+'.blocked-cells').write_text(''.join(f'{i} {z}\n' for i,z in sorted(blocked)))
 Path(str(out)+'.unprotected-rows').write_text(''.join(f'{x}\n'for x in unprotected_ids))
 res=dict(scope='selected tree donation flags; no inverse cover',rows=rows,donors=donors,strict_bad_rows=len(strict_ids),strict_good_rows=rows-len(strict_ids),strict_bad_donors=strict_bad,strict_fires=strict_fires,unprotected_bad_rows=len(unprotected_ids),unprotected_bad_donors=unprotected_bad,unprotected_fires=unprotected_fires,distinct_flagged_cells=len(cells))
 Path(str(out)+'.json').write_text(json.dumps(res,indent=2)+'\n');print(res,flush=True)
run(Path(sys.argv[1]),sys.argv[2])
