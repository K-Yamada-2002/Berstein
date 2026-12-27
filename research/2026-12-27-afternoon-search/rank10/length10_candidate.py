"""Candidate generation only: extend the existing necessary landing screen
to minimum remaining length four, using actual rank-4 residual data.
No proof without full inverse/local verification and independent audit."""
from pathlib import Path
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
import sys,json,time
root=Path(sys.argv[2]).resolve();p=Path(sys.argv[1]).resolve()/'2026-12-25-revisable'
sys.path.insert(0,str(p/'local'));import four
from active import N,W,D,Q,Controller
from forbidden import compatible
stats=json.load(open(p/'branch/layers.json'))
c=Controller(root/'chart',stats)
WORDS=[(17,'1121311231'),(17,'1131211231'),(32,'32113121123'),(32,'321121311231'),(32,'3231323132')]
# exact candidate lower lies strictly above the independently screened cap.
LOWER=F('4.311744152620');UPPER=F('4.312')
# Bind original fixed-table physical entrance without repeating earlier rank proof.
cfg=json.load(open(p.parent/'2026-12-20-width/hazel.json'))
from chart import Chart
from verify import Binding
chart=Chart(tuple(cfg['bans']),cfg['width'],cfg['grid'],cfg['scale'],split=tuple(cfg['split']),group=cfg['group'])
bind=Binding(chart,(root/'rows').read_text().splitlines())
entry=bind.chain(cfg['roots'][:1],LOWER,UPPER);assert entry[0]['cell']==62405
del bind
print('entry',entry,flush=True)
limits=c.width_bounds();assert max(len(w)for m in limits.values()for _,w in m)==6
# Retain the same necessary width condition for long replacement suffixes.
threshold=F(Q,c.cuts[0]);bounds=[limits[t,b][i,w] for i in range(34)for n in (1,2)for w,end in c.words(i,n,True)for t in (end,c.part[end])if t>=0 and c.active[t]for b in range(N)]
assert min(bounds)>=threshold
# Precompute exactly which rank/state pairs will be consulted; avoid loading
# all four early rank files, since only rank 4 is needed here.
terms=[];needed=set()
for origin,text in WORDS:
 word=tuple(map(int,text));hist=[origin]
 for d in word:
  i=hist[-1];assert c.active[i]&(1<<d);hist.append(c.adj[i][d-1])
 for s in range(7):
  l=len(word)-s;assert 4<=l<19
  for t in (hist[s],c.part[hist[s]]):
   if t<0 or not c.active[t]&(1<<word[s]):continue
   x,y=c.coordinate(t,word[s:],hist[-1])
   for other in range(N):
    lim=limits[t,other].get((origin,word[:s]),0)if s else None
    if s and not lim:continue
    for side,(i,j) in enumerate(((t,other),(other,t))):
     for flip in (0,1):
      g=(i*N+j)*2+flip;needed.add((l,g));terms.append((origin,text,s,l,other,side,flip,g,x,y,lim))
bins=defaultdict(list);n=0;start=time.monotonic()
for fname in ['lowres','bres']:
 for line in (root/fname).open():
  rk,idx,*b=map(int,line.split());g,k=divmod(idx,W)
  if (rk,g) not in needed:continue
  a=bins[rk,g];assert not a or a[-1][0]<k;a.append((k,b));n+=1
print('bins',len(bins),'records',n,'terms',len(terms),'seconds',time.monotonic()-start,flush=True)
flags=[];counts=defaultdict(int)
for origin,text,s,p0,other,side,flip,g,x,y,lim in terms:
 for k,band in bins[p0,g]:
  if s and lim < (F(c.cuts[k],Q)if side else F(Q,c.cuts[k+1])):continue
  for a,b in zip(band[::2],band[1::2]):
   for z in range(a,b):
    if compatible(c,k,side,flip,x,y,other,z):
     flags.append((g*W+k,z,side,s,origin,text));counts[origin,text]+=1
assert len(flags)==len(set(flags))
flags=sorted(flags)+[(idx,z,0,0,0,'-')for idx,z in four.EXTRA]
prefix={(i,w[:s])for _,_,_,s,i,w in flags if s}
root_flags=[v for v in flags if v[0]==62405]
d=' '.join(map(str,c.active))+'\n'+''.join(' '.join(map(str,f))+'\n'for f in flags)
Path('length10.flags.txt').write_text(d)
r=dict(words=WORDS,entry=entry,lower=str(LOWER),upper=str(UPPER),counts=[[i,w,n]for (i,w),n in counts.items()],flags=len(flags),extra=len(four.EXTRA),prefixes=len(prefix),root_flags=root_flags,flag_sha=sha256(d.encode()).hexdigest(),early_rank4_records=sum(len(v)for (p,g),v in bins.items()if p==4),source=sha256((root/'bres').read_bytes()).hexdigest(),early=sha256((root/'lowres').read_bytes()).hexdigest())
Path('length10-plan.json').write_text(json.dumps(r,indent=2)+'\n')
print('FINAL',r,flush=True)
