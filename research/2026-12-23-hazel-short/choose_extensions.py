"""Greedy short extensions of Hazel, with exact independent maximum checks.
Search only, not a table closure proof."""
import sys,json
from pathlib import Path
from functools import lru_cache
from fractions import Fraction as F
H=Path(__file__).resolve().parent;W=H.parent/'2026-12-20-width'
sys.path.insert(0,str(W));sys.path.insert(0,str(W/'search'))
from languages import reduce_bans,large_window
from chart import Chart,Language,digits
from maxima import maximum
BASE=json.loads((W/'hazel.json').read_text())['bans']
def choose(cap,length,policy):
 words,lg=reduce_bans(BASE)
 for _ in range(100):
  high,a,b=large_window(words)
  if high<=cap+1e-13:return words
  @lru_cache(None)
  def ext(w):return [float(lg.endpoint_outer(digits(w),m)[int(not m)]) for m in (True,False)]
  Z=[]
  for j in range(1,length-1):
   for k in range(1,length-j):
    u,v=a[:j],b[:k];w=u[::-1]+'3'+v
    x,X=ext(u);y,Y=ext(v)
    if x+y+3>cap+1e-12:
     # Prefer shorter, or narrower fixed cylinders, or a balanced center.
     if policy=='short':key=(0,len(w),abs(j-k),-x-y)
     elif policy=='balance':key=(0,abs(j-k),len(w),-x-y)
     else:key=(0, X+Y-x-y,len(w),abs(j-k))
    elif len(w)==length:key=(1,(cap-3-x-y)/max(X+Y-x-y,1e-15),abs(j-k))
    else:continue
    Z.append((key,w))
  if not Z:return None
  _,w=min(Z);words,lg=reduce_bans(words+[w,w[::-1]])
 return None
out=[]
for cap in (4.3118,4.3115,4.311,4.3105,4.31,4.308,4.305):
 for L in (6,7,8,9,10):
  for policy in ('short','balance','narrow'):
   try:
    bans=choose(cap,L,policy)
    if not bans or any(bans==e['bans'] for e in out):continue
    z=maximum(bans)
    if F(z['upper'])>F(str(cap)):continue
    c=Chart(tuple(bans),1,1,'1',memory=1,group='23+12')
    x=dict(cap=cap,length=L,policy=policy,bans=bans,new=sorted(set(bans)-set(BASE)),n=c.n,ordinary=len(c.reps),maximum=z)
    out.append(x);print(cap,L,policy,len(bans),c.n,z['upper'],x['new'],flush=True)
    (H/'candidates.json').write_text(json.dumps(out,indent=2))
   except (AssertionError,ValueError,IndexError,TypeError) as e:print('skip',cap,L,policy,str(e)[:30],flush=True)
