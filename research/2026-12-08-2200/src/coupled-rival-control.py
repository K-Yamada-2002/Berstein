"""Exact counterfactual fixture: absolute hulls overlap, paired height still loses.
The boundary intervals are allowed arbitrary tail values for this control."""
from fractions import Fraction as F
import json
def mob(w,t):
 for d in reversed(w):t=1/(int(d)+t)
 return t
w="31213";f=lambda t:mob("1213",t)
X=(F(1,4),F(1,2));Y=(F(500001,10**6),F(4,5))
mark=[3+X[i]+f(Y[i])for i in (0,1)]
rival=[3+f(X[i])+Y[i]for i in (0,1)]
# Short - long is increasing on J for a proper contracting prefix.
# Thus (rival - mark) is minimized at X.hi, Y.lo.
gap=f(X[1])-X[1]+Y[0]-f(Y[0])
assert gap>0 and rival[0]<mark[1]
u=(rival[0]+mark[1])/2
assert mark[0]<u<F(22,5)
print(json.dumps(dict(word=w,mark=0,rival=4,incoming=list(map(str,X)),outgoing=list(map(str,Y)),
 mark_box=list(map(str,mark)),rival_box=list(map(str,rival)),absolute_ceiling=str(u),
 coupled_lower=str(gap))))
