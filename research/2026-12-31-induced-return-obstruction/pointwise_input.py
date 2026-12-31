'''Exact normalized edge geometries at rational midpoint past shape.
Each endpoint and width outward-rounded independently to 2^-48.
For optimistic necessary closure at every selected rational parameter.
'''
from fractions import Fraction as F
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text().split();it=iter(s);N,Q=map(int,[next(it),next(it)]);D=2**48
S=[]
for _ in range(N):
 name=next(it);a,b,r,t=[F(int(next(it)),Q)for _ in range(4)];cnt=int(next(it));P=[]
 for j in range(cnt):
  dst=int(next(it));w=next(it);M=[int(next(it))for _ in range(4)];P.append((dst,w,M))
 S.append((name,a,b,r,t,P))
def rd(x):assert 0<=x<=1;return int((x*D).__floor__()),int((x*D).__ceil__())
def val(M,x):a,b,c,d=M;return (a*x+b)/(c*x+d)
print(N,D)
for i,(name,a,b,r,t,P)in enumerate(S):
 print(name,len(P)+1);R=r+(t-r)*F(sys.argv[2] if len(sys.argv)>2 else "1/2")
 def A(x):return (x-a)/(b-a)*(1+R*b)/(1+R*x)
 for j,w,M in P+[(i,'-',[1,0,0,1])]:
  _,l,h,_,_,_=S[j];l,h=sorted([val(M,l),val(M,h)]);assert a<=l<h<=b
  l,h=A(l),A(h);assert 0<=l<h<=1
  print(j,w,0 if w in ('-','~')else len(w)%2,*rd(l),*rd(h),*rd(h-l))
