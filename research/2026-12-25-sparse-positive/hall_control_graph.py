"""Known easy positive control: complete C({1,2,3,4}) language."""
from fractions import Fraction as F
from macro_exact import matrix,val,tr
from itertools import product
from pathlib import Path
import sys,json
K=int(sys.argv[1]);M=int(sys.argv[2]);out=sys.argv[3];Q=10**12
def outer(a,b):return F(a*Q//1,Q),F(-((-b*Q)//1),Q)
a,b=F(1,5),F(5,6)
for _ in range(20):a,b=outer(1/(4+b),1/(1+a))
B=a,b; assert all(a<=1/(d+b)<=1/(d+a)<=b for d in range(1,5))
S=['2'*K]+[w for w in map(''.join,product('1234',repeat=K)) if w!='2'*K];index={w:i for i,w in enumerate(S)}
R=[outer(*sorted(val(tr(matrix(w)),x)for x in B))for w in S]
R=[(x-F(10,Q),y+F(10,Q))for x,y in R]
W=[w for n in range(1,M+1) for w in map(''.join,product('1234',repeat=n))]
with open(out,'w')as f:
 print(len(S),Q,file=f)
 for i,p in enumerate(S):
  print('hall_'+p,*[int(x*Q)for x in (*B,*R[i])],len(W),file=f)
  for w in W:
   j=index[(p+w)[-K:]];T=matrix(w);assert all(R[j][0]<=val(tr(T),x)<=R[j][1]for x in R[i]),(i,w,j)
   print(j,w,*T,file=f)
print(dict(root=S[0],states=len(S),moves=len(W),tail=[str(x)for x in B]))
