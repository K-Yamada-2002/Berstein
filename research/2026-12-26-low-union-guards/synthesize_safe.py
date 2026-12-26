#!/usr/bin/env python3
import sys,json,itertools
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from collections import deque
ABC='123';J=(F(1,4),F(4,5))
@lru_cache(None)
def cf(w):
 a,b=J
 for d in w[::-1]:a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
# Tree uses interval upper bound. Terminating upper-unsafe nodes adds forbidden words.
def make(cap,depth,baseline=()):
 # More restrictive if baseline words explicitly forbidden, but allows pruning by known necessary bans.
 # Pull symmetry by recording both orientations.
 banned=set(baseline);stack=[('','')];safe=0;ambiguous=0;necessary=0;checked=0
 while stack:
  l,r=stack.pop();t=l[::-1]+'3'+r
  if any(w in t for w in banned):continue
  checked+=1;a,b=cf(l);c,d=cf(r)
  if b+d+3<=cap:safe+=1;continue
  if a+c+3>cap or len(l)==len(r)==depth:
   if a+c+3>cap:necessary+=1
   else:ambiguous+=1
   banned|={t,t[::-1]};continue
  if len(r)==depth or (len(l)<depth and b-a>=d-c):
   stack.extend((l+x,r)for x in ABC)
  else:stack.extend((l,r+x)for x in ABC)
 # Banned words covering others suffice; all removed words contain retained short word.
 reduced=[]
 for w in sorted(banned,key=lambda w:(len(w),w)):
  if not any(x in w for x in reduced):reduced.append(w)
 assert set(reduced)=={w[::-1]for w in reduced}
 return reduced,dict(safe=safe,ambiguous=ambiguous,necessary=necessary,checked=checked)
def audit(bans,cap,depth):
 # Independent BFS order and symmetric alternation; verify all legal windows.
 queue=[('','')];count=0;cut=0;largest=F(0)
 for l,r in queue:
  if any(w in l[::-1]+'3'+r for w in bans):continue
  a,b=cf(l);c,d=cf(r);x=3+b+d;count+=1
  if x<=cap:
   largest=max(largest,x);cut+=1;continue
  assert len(l)<depth or len(r)<depth,(l,r,x)
  if len(l)<=len(r) and len(l)<depth:queue.extend((l+t,r)for t in ABC)
  else:queue.extend((l,r+t)for t in ABC)
 return dict(legal_windows=count,terminal_safe=cut,safe_upper=str(largest),safe_upper_float=float(largest))
def accept(bans):
 P={''}|{w[:i]for w in bans for i in range(1,len(w))}
 def step(s,d):
  v=s+d
  if any(v.endswith(w)for w in bans):return None
  return max((w for w in P if v.endswith(w)),key=len)
 S=[''];R=[[] for i in range(100000)][:1];idx={'':0}
 for s in S:
  row=[]
  for d in ABC:
   t=step(s,d)
   if t is None:row.append(-1);continue
   if t not in idx:idx[t]=len(S);S.append(t)
   row.append(idx[t])
  if s=='':R=[row]
  else:R.append(row)
 return S,R
def inclusion(A,B):
 a,AE=accept(A);b,BE=accept(B);Q=[(0,0,'')];seen={(0,0)}
 for i,j,w in Q:
  for d,x in enumerate(AE[i],1):
   if x<0:continue
   y=BE[j][d-1];t=w+str(d)
   if y<0:return False,t
   if (x,y)not in seen:seen.add((x,y));Q.append((x,y,t))
 return True,len(seen)
CP26=['11131112','11131113','1312','1313','21113111','2131','31113111','3131']
F5=['1312','2131','1313','3131','1113111']
def gen(cap,depth):
 bans,info=make(cap,depth,('1313','3131')) # short known necessary at these caps
 res=audit(bans,cap,depth);S,R=accept(bans)
 doc=dict(cap=str(cap),radius=depth,bans=bans,ban_count=len(bans),max_ban=max(map(len,bans)),raw_states=len(S),**info,**res,
 inclusion_cp26=inclusion(CP26,bans),inclusion_f5=inclusion(F5,bans),new_vs_cp26=inclusion(bans,CP26))
 print({k:v for k,v in doc.items()if k!='bans'},flush=True)
 Path('safe-'+str(float(cap))+'-r'+str(depth)+'.json').write_text(json.dumps(doc,indent=2)+'\n')
if __name__=='__main__':
 for cap in map(F,sys.argv[1].split(',')):
  for depth in map(int,sys.argv[2].split(',')):gen(cap,depth)
