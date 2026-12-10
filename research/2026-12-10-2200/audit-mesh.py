"""Independent exact check of emitted cuts and zero bins, not of positive counts."""
import json,sys
from pathlib import Path
from core import roots,Q,height
for p in map(Path,sys.argv[1:]):
 data=json.loads(p.read_text());v=data.get('v',data)
 C=v['counts'];lo,hi,step,scale=map(int,(v['loGrid'],v['hiGrid'],v['step'],v['scale']))
 assert len(C)==(hi-lo+step-1)//step
 for w in v['bans']:
  m=len(w)//2
  assert len(w)%2==1 and w[m]=='3'
  assert height(w[:m][::-1],w[m+1:])[0]>Q(hi,scale),(p,w)
 z=0
 for k,c in enumerate(C):
  assert isinstance(c,int) and c>=0
  if c:continue
  y,r=roots(Q(lo+k*step,scale),Q(min(hi,lo+(k+1)*step),scale),35,2000)
  assert not y,(p,k,len(y),r)
  z+=1
 print(json.dumps(dict(file=str(p),checked_bans=len(v['bans']),excluded_bins=z)))
