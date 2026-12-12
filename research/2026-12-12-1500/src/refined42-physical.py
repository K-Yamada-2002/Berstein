"""Independent exact range screening, no atlas. Sound for exclusions only with no unresolved leaves."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import json
lo,hi=F(840499,200000),F(840501,200000)
def bound(w,t=F(0)):
 for a in reversed(w):t=1/(int(a)+t)
 return t
def run(r,B):
 @lru_cache(None)
 def valid(w):return not any(b in w for b in B)
 A='123'; L,R=r.split('/')
 def ext(w):return [w+a for a in A if valid(w+a)]
 tail='2'*90
 def find():
  s=[(L,R)]; counter=dict(visited=0,disjoint=0,unresolved=0,max_depth=0)
  witness=None
  while s:
   l,r=s.pop()
   if not valid(l) or not valid(r):continue
   counter['visited']+=1
   def extbox(w):
    return sorted((bound(w),bound(w,F(1))))
   a,b=extbox(l);c,d=extbox(r);x,y=3+a+c,3+b+d
   if max(lo,x)>min(hi,y):counter['disjoint']+=1;continue
   counter['max_depth']=max(counter['max_depth'],len(l)+len(r))
   z=3+bound(l+tail)+bound(r+tail)
   W=sorted((3+bound(l+tail,F(0))+bound(r+tail,F(0)),3+bound(l+tail,F(1))+bound(r+tail,F(1))))
   # Both arms may have differing parity, so bound each independently.
   e,f=extbox(l+tail);g,h=extbox(r+tail);W=(3+e+g,3+f+h)
   if lo<W[0]<=W[1]<hi and valid(l+tail) and valid(r+tail):
    dig=10**21
    return counter,dict(left=l,right=r,period='2',floor=dig*W[0].numerator//W[0].denominator,ceil=-(-dig*W[1].numerator//W[1].denominator))
   if len(l)+len(r)>=32:counter['unresolved']+=1;continue
   if b-a>=d-c:s.extend((wl,r)for wl in ext(l))
   else:s.extend((l,wr)for wr in ext(r))
  return counter,None
 stat,w=find()
 return dict(stat,witness=w,excluded=w is None and stat['unresolved']==0)
for x in map(json.loads,Path('refined42.jsonl').read_text().splitlines()):
 if x.get('guard_independent'):
  p=run(x['root'],['131','323' if x['grammar']=='B323' else '313'])
  print(json.dumps(dict(grammar=x['grammar'],root=x['root'],atlas_physical=x.get('physical',False),**p)),flush=True)
