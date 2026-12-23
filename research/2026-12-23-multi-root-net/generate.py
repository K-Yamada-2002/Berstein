"""Generate safe languages and candidate root hull intervals (heuristic)."""
import json,sys
from pathlib import Path
from itertools import product
HERE=Path(__file__).resolve().parent
W=HERE.parent/'2026-12-20-width'
sys.path.insert(0,str(W/'search'));sys.path.insert(0,str(W))
from languages import choose
from chart import Chart,UNIT
from fractions import Fraction as F
def root(c,w):
 try:s=c.index[c.key(tuple(map(int,w)))]
 except KeyError:return None
 l,L,h,H=c.ends[s]
 def val(t):
  for d in w[::-1]:t=1/(int(d)+t)
  return t
 return s,*sorted((val(F(l,UNIT)),val(F(H,UNIT))))
def main():
 data=[]
 for target in (4.09999,4.105,4.11,4.115,4.12,4.125,4.13,4.135,4.14,4.145,4.15,4.155,4.16,4.165):
  for length in (7,8,9):
   try: result=choose(target,length)
   except (ValueError, AssertionError, IndexError):continue
   if result is None:continue
   high,bans=result
   if high>target+1e-10:continue
   if any(bans==e['bans'] for e in data):continue
   try:c=Chart(tuple(bans),24,64,'2.42',memory=1)
   except (AssertionError,ValueError):continue
   roots=[]
   for k in range(1,5):
    for d in product('123',repeat=k):
     w=''.join(d);hull=root(c,w)
     if hull:roots.append((w,*hull))
   pairs=[]
   for i,(a,s,l,h) in enumerate(roots):
    for b,t,u,v in roots[i:]:
     lo,hi=float(3+l+u),float(3+h+v)
     if hi<target+1e-5 or lo>target+.02:continue
     a0=max(lo,target+1e-5);b0=min(hi,target+.02)
     if b0-a0<.00015:continue
     pairs.append([b0-a0,a,b,s,t,lo,hi])
   pairs.sort(reverse=True)
   e=dict(target=target,length=length,upper=high,bans=bans,states=c.n,pairs=pairs[:150])
   data.append(e);print(target,length,high,len(bans),c.n,len(pairs),flush=True)
   (HERE/'candidates.json').write_text(json.dumps(data,indent=2))
if __name__=='__main__':main()
