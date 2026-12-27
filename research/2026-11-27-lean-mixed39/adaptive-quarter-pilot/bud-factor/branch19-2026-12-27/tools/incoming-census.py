"""Independent exact count of all possible *incoming path pairs* before
any parent geometry or replacement proof. Uses previously checked axis
census; the first-pass counter in the numerical verifier can stop early
on a refused flag. Counts alone do not certify the inverse covering."""
from pathlib import Path
from collections import Counter,defaultdict
from hashlib import sha256
import json
root=Path(__file__).resolve().parent.parent
chart=root/'rank127/state/chart'; axes=root/'restored/data19/axis-progress.tsv'; flags=root/'rank127/run/full-flags.txt'
first=root/'rank127/run/local-first-receipt.json'
def digest(p):return sha256(p.read_bytes()).hexdigest()
ls=chart.read_text().splitlines();N,W,D,T,Q=map(int,ls[0].split());assert (N,W,D,T)==(42,419,208,64)
adj=[list(map(int,l.split()))[:3]for l in ls[1:N+1]]
with flags.open()as f:
 mask=list(map(int,next(f).split()));fs=[]
 for l in f:
  id,z,side,s,i,w=l.split();fs.append((int(id),int(z),int(side),int(s),int(i),w))
# C++ stores flags in each row in input order; its job order is row order.
fs=sorted(fs,key=lambda z:z[0]);assert len(fs)==106158
prefix={(i,w[:s])for _,_,_,s,i,w in fs if s};assert len(prefix)==14
allc=Counter();match=Counter();keys=set();ident=set();n=0
with axes.open()as f:
 for l in f:
  x,y,follow,charge,w=l.split();x,y,follow,charge=map(int,(x,y,follow,charge))
  w=''if w=='-'else w
  assert 0<=x<N and 0<=y<N and len(w)<=8
  assert (x,y,w) not in keys;keys.add((x,y,w));n+=1
  allc[y,len(w)]+=1
  if x==y and not w:ident.add(y)
  t=x
  for k,d in enumerate(w):
   if k>0 and (t,w[k:])in prefix:match[y,t,w[k:],len(w)]+=1
   t=adj[t][int(d)-1];assert t>=0
assert n==531071 and len(ident)==N
res=json.load(first.open());bad=set(res['failed']);assert len(bad)==4807
stats=defaultdict(lambda:[0,0,0,0,0]);pcounts=[]
for fid,(id,z,side,s,i,w)in enumerate(fs):
 g=id//W//2;x,y=divmod(g,N);t,u=(y,x)if side else (x,y)
 count=0
 for a in range(s+1 if s else 0,9):
  c=match[t,i,w[:s],a]if s else allc[t,a]
  for b in range(9-a):count+=c*allc[u,b]
 if not s: count-=1
 assert count>=0
 pcounts.append(count)
 key=f'{i}:{w}:{s}'
 a=stats[key];a[0]+=1;a[1]+=count
 if fid in bad:a[2]+=1;a[3]+=count
 else:a[4]+=count
lower=sum(p for i,p in enumerate(pcounts)if i not in bad)
upper=sum(pcounts)
assert lower<=res['pairs']<=upper
out=dict(scope='all candidate pairs before inverse ratio/height and per-flag early exit, not replacement cover',axis_count=n,flags=len(fs),prefixes=len(prefix),successful_flags=len(fs)-len(bad),refused_flags=len(bad),pair_count_successful=lower,pair_count_refused_max=upper-lower,all_candidate_pairs=upper,original_first_pass_pairs=res['pairs'],actual_refused_prefix_pairs=res['pairs']-lower,not_visited_due_to_early_refusal=upper-res['pairs'],identity_excluded=len(ident),per_group=dict(stats),pins={p.name:digest(p)for p in [chart,axes,flags,first]})
(root/'work19/incoming-census.json').write_text(json.dumps(out,indent=2)+'\n')
print({k:v for k,v in out.items()if k not in ('per_group','pins')})
