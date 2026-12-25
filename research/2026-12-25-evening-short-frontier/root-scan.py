from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations_with_replacement
import sys,json
p=Path('../../guard22/research/2026-12-20-width').resolve();sys.path.insert(0,str(p))
from chart import Chart,digits
from verify import Binding
cfg=json.load(open(p/'hazel.json'));bans=['3211','21123','31123']
c=Chart(tuple(cfg['bans']+bans),cfg['width'],cfg['grid'],cfg['scale'],split=tuple(cfg['split']),memory=cfg.get('memory',2),group='23')
rows=['0 208']*(2*c.n*c.n*c.width);bind=Binding(c,rows)
tails={}
for k in range(2,9):
 for w in map(''.join,product('12',repeat=k)):
  if c.key(digits(w)) not in c.index:continue
  try:tails[w]=bind.side(w)
  except AssertionError:continue
bind.side=lambda w: tails[w]
# Use center 3 and root pairs containing 1 and 2 only. Exact root hull
# and exact Binding verification; cap for THIS new root not yet checked.
out=[]
from bisect import bisect_right
for w,v in combinations_with_replacement(tails,2):
 a,b=tails[w],tails[v]
 if sum(len(t)for t in (w,v))>13:continue
 l,h=3+a[2][1]+b[2][1],3+a[3][0]+b[3][0]
 low=max(l,F('4.3088'));high=min(h,F('4.3118'))
 if high-low<F('0.00002'):continue
 # Ratio may straddle bin; exact Binding handles it.
 try:_,_,r=next(bind.bands(w,v))
 except (AssertionError,StopIteration):continue
 idx=r['cell']; target=(low+high)/2
 candidates=[]
 x0,x1=tails[w],tails[v]
 flip=(x0 if x0[4][0]>=x1[4][0] else x1)[1]
 estimate=int((target-l)/(h-l)*208)
 if flip:estimate=207-estimate
 for a0 in range(max(0,estimate-3),min(208,estimate+4)):
  # affine hull of each height atom exact, cheap via endpoints then Binding.
  rows[idx]=f'{a0} {a0+1}'
  lo,hi,s=next(bind.bands(w,v))
  if low<=lo<hi<=high:candidates.append((abs((lo+hi)/2-target),a0,lo,hi))
 rows[idx]='0 208'
 if not candidates:continue
 _,atom,lo,hi=min(candidates)
 out.append(dict(pair=[w,v],len=len(w)+len(v),hull=[str(float(l)),str(float(h))],cell=idx,atom=atom,lo=str(float(lo)),hi=str(float(hi)),bin=r['bin'],window=float(high-low)))
out.sort(key=lambda a:(a['len'],-a['window'],abs(a['bin'])))
used=set();res=[]
for r in out:
 if (r['cell'],r['atom'])in used:continue
 used.add((r['cell'],r['atom']));res.append(r)
json.dump(res,open('root-scan.json','w'),indent=2)
for r in res[:25]:print(r,flush=True)
print('total',len(res))
