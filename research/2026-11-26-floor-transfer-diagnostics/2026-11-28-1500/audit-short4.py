"""Independent integer-matrix audit of the narrow short-4 grammar obstruction."""
from fractions import Fraction as Q
from collections import deque
from functools import lru_cache
import json
B=("313","11312","21311","21312")
# Marked max is required to be in the target closed interval for this *model*.
LO,HI=Q("4.37475"),Q("4.37476")
J=(Q(1,4),Q(4,5))
def legal(s):return all(w not in s for w in B)
@lru_cache(None)
def f(s):
    u,v,w,z=1,0,0,1
    for d in map(int,s):u,v,w,z=v,u+d*v,z,w+d*z
    return sorted((u*x+v)/(w*x+z) for x in J)
q=deque([("","")]);n=h=0
while q:
    l,r=q.popleft()
    n+=1
    if 3+f(l)[0]+f(r)[0]>HI or 3+f(l)[1]+f(r)[1]<LO:continue
    x=l[::-1]+'3'+r
    if any(a=='3' and i!=len(l) and 3+f(x[:i][::-1])[0]+f(x[i+1:])[0]>HI
           for i,a in enumerate(x)):
        h+=1;continue
    assert min(len(l),len(r))<12
    if len(l)<=len(r):q.extend((l+d,r) for d in '123' if legal(l+d))
    else:q.extend((l,r+d) for d in '123' if legal(r+d))
print(json.dumps({"interval":[str(LO),str(HI)],"nodes":n,"competitor_prunes":h,"excluded_in_model":True}))
