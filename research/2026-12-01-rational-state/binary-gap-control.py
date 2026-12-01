from fractions import Fraction as Q
from functools import cache
import json,sys
from audit_rational_lasso import mat
A,B=map(Q,sys.argv[1:3]);A-=3;B-=3
J=(Q(1,3),Q(3,4))
@cache
def hull(w):
 a,b,c,d=mat(w)
 return sorted((a*x+b)/(c*x+d) for x in J)
def search():
 stack=[("", "")]
 maxd=0;nodes=0;leaves=0
 while stack:
  p,q=stack.pop();nodes+=1
  a,b=hull(p);c,d=hull(q);maxd=max(maxd,len(p),len(q))
  if b+d<A or a+c>B:leaves+=1;continue
  if len(p)+len(q)>60:
   return dict(reject=False,witness_frame=[p,q],nodes=nodes,leaves=leaves)
  side=b-a>=d-c
  stack.extend((p+x,q)if side else(p,q+x)for x in '12')
 return dict(reject=True,nodes=nodes,leaves=leaves,maxdepth=maxd)
print(json.dumps(search()))
