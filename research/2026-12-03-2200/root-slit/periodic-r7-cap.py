"""Simple periodic witness for the algebraic R7 noncentral threshold."""
from math import isqrt
from fractions import Fraction as F
import json
W='121212131113'
B='1313,21312,311131213,312131113,3131,131212131,3121213'.split(',')
X=(F(1,4),F(4,5))
assert all(x not in W*3 for x in B)
def tail(w,a):
 for d in reversed(w):a=1/(int(d)+a)
 return a
def hull(w):return sorted(tail(w*10,a)for a in X)
def fixed(w):
 a,b,c,d=1,0,0,1
 for x in map(int,w):a,b,c,d=b,a+x*b,d,c+x*d
 assert (a-d)**2+4*b*c>0 and c>0
 # For the chosen two periods show the common squarefree part without a CAS.
 Q=(a-d)**2+4*b*c;factor=isqrt(Q//53295)
 assert factor>0 and Q==factor*factor*53295
 return F(a-d,2*c),F(factor,2*c)
rows=[]
N=len(W)
i=W.index('3')
for j,d in enumerate(W):
 l=''.join(W[(j-k)%N]for k in range(1,N+1))
 r=''.join(W[(j+k)%N]for k in range(1,N+1))
 a,b=hull(l);c,e=hull(r)
 rows.append((a+c+int(d),b+e+int(d),l,r))
a,b,l,r=rows[i]
p,q=fixed(l);s,t=fixed(r)
assert 3+p+s==0 and q+t==F(14,739)
w=[]
for j,(u,v,h,k) in enumerate(rows):
 if j==i:continue
 if v<a:continue
 assert W[j]=='3'
 p,q=fixed(h);s,t=fixed(k)
 assert 3+p+s==0 and q+t==F(14,739)
 w.append(j)
print(json.dumps(dict(digits=W,legal=True,maximal_phases=[i,*w],value='14*sqrt(53295)/739',L_and_M=True)))
