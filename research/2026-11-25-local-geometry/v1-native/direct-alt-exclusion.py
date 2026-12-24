"""Independent necessary-word exclusion at the A-prime/B-prime rooted collar."""
from fractions import Fraction as F
from functools import cache
import sys,json
J=(F('0.2637'),F('0.7914'))
A,B='1212312123122','2123313312121'
q=F(41,10)
R=json.load(open(sys.argv[1]))
radius=F(sys.argv[2]) if len(sys.argv)>2 else F('0.00000000000007')
assert radius>0
@cache
def H(p):
 a,b,c,d=1,0,0,1
 for j in p:a,b,c,d=b,a+int(j)*b,d,c+int(j)*d
 return sorted((a*t+b)/(c*t+d) for t in J)
assert all(J[0]<=H(d)[0]<=H(d)[1]<=J[1] for d in '123')
assert len(R)==39 and all(
 any(3+H(w[:k][::-1])[0]+H(w[k+1:])[0]>q+radius for k,d in enumerate(w) if d=='3')
 for w in R)
def good(a,b):return not any(w in a[::-1]+'3'+b for w in R)
assert good(A,B)
N=[(A,B)]
for D in range(100):
 G=[]
 for a,b in N:
  x,y=H(a);u,v=H(b)
  if 3+y+v<q-radius or 3+x+u>q+radius:continue
  if y-x>=v-u:G.extend((a+t,b) for t in '123' if good(a+t,b))
  else:G.extend((a,b+t) for t in '123' if good(a,b+t))
 if not G:
  print('All admissible centered pairs with this fixed collar excluded:',str(radius),'visited layers',D+1);break
 N=G
 if len(N)>100_000:raise ValueError('unstable outer search')
else:raise ValueError('not excluded within cap')
