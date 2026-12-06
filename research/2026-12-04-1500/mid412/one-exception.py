from fractions import Fraction as F
from functools import lru_cache
from collections import deque
from json import dumps
lo,hi=map(F,['4.12549846604','4.12549853436'])
J=(F(1,4),F(4,5))
@lru_cache(None)
def box(w):
 a,b=J
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def bad(w):return sum(w[i:i+2]in('13','31') for i in range(len(w)-1))
def near(a,b):
 # Every 3 with adjacent 1 is in the fixed prefixes. Extra 222222 ensures no seam accident.
 cap=F(4)
 for w,z in ((a,b),(b,a)):
  for j,d in enumerate(w):
   if d!='3':continue
   if (('3'+w+'2')[j],('3'+w+'2')[j+2]).count('1')==0:continue
   t=3+box(w[j+1:])[1]+box(w[:j][::-1]+'3'+z)[1]
   cap=max(cap,t)
 return cap
Q=deque([('','')]);v=0
while Q and v<250000:
 a,b=Q.popleft();v+=1
 x,y=box(a);s,t=box(b);l,r=3+x+s,3+y+t
 if r<=lo or l>=hi:continue
 if lo<l<r<hi and a and b:
  cap=near(a+'222222',b+'222222')
  if cap<lo:
   print(dumps(dict(found=True,nodes=v,words=[a,b],hull=[str(l),str(r)],rival=str(cap),approx=[float(l),float(r)])));break
 if len(a)+len(b)>=50:continue
 if y-x>=t-s:Q.extend((a+d,b)for d in '123' if bad(a+d)+bad(b)<=1)
 else:Q.extend((a,b+d)for d in '123' if bad(a)+bad(b+d)<=1)
else:print(dumps(dict(found=False,nodes=v,queued=len(Q))))
