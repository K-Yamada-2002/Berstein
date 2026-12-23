from pathlib import Path
from fractions import Fraction as F
from functools import cache
import json
B=['1313','21312','3131']; RV=[x[::-1] for x in B]; R=16
@cache
def bounds(w):
 a,b=F(1,4),F(4,5)
 for d in reversed(w): a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def legal(w,dirs):return not any(x in w for x in dirs)
def build(cap,a,b):
 fixed={-i:d for i,d in enumerate(a,1)}|{i:d for i,d in enumerate(b,1)}|{0:'3'}
 def propose(l,r,k,d):
  w=l[::-1]+'3'+r
  if k is None:
   if not legal(w,RV if d else B):return '.'
  else:
   i=k-len(l); j=-i
   if any(fixed.get(i+n,w[n])!=w[n] for n in range(len(w))):return '.'
   if j<0 and not legal(w,B) or j>=len(w) and not legal(w,RV):return '.'
   if 0<=j<len(w) and (not legal(w[:j],RV) or not legal(w[j+1:],B)):return '.'
  x,y=bounds(l); u,v=bounds(r)
  if 3+y+v<=cap:return '.'
  if 3+x+u>cap or len(l)==len(r)==R:raise ValueError((l,r,k,d))
  left=len(r)==R or len(l)<R and y-x>=v-u
  return ('L' if left else 'R')+''.join(propose(l+x,r,k,d) if left else propose(l,r+x,k,d) for x in '123')
 return dict(bulk=[propose('','',None,d) for d in (False,True)],
             near={k:propose('','',k,False) for k in range(-R,R+1) if k})
profiles=[]
for which,cap,roots in [(39,F(1751,400),['12/12','11/132','11/133']),
                        (42,F('4.377195839'),['111132/13321','111132/133213','111133/133211'])]:
 for ab in roots:
  result=build(cap,*ab.split('/'))
  print(which,ab,len(result['bulk'][0]),max(map(len,result['near'].values())),flush=True)
  profiles.append(dict(which=which,cap=str(cap),root=ab,bans=B,radius=R,**result))
Path('guards.json').write_text(json.dumps(profiles,indent=2)+'\n')
