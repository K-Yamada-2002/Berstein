from fractions import Fraction as F
from itertools import product
import json,gzip,sys
M=json.load(open(sys.argv[1]));J=(F(5,19),F(19,24));G=F(139957,34155);W=(F(41,10),F(2051,500));Q=10**18;lo,hi=map(lambda x:int(x*Q),W);H=(F(640646871,156250000),F(41001433331,10**10));hl,hh=map(lambda x:int(x*Q),H)
assert H[0]<F(2866,699)<H[1] and H[0]<F(2907,709)<H[1]
# Verify exact smallest two reduced denominators entering the former largest outer hole.
from math import gcd
rat=[]
for q in range(1,710):
 for p in range(int(H[0]*q)+1,int(H[1]*q)+1):
  if gcd(p,q)==1 and H[0]<F(p,q)<H[1]:rat.append(F(p,q))
assert rat==[F(2866,699),F(2907,709)]
floor=lambda x:x.numerator//x.denominator
ceil=lambda x:-floor(-x)
def mat(w):
 a,b,c,d=1,0,0,1
 for k in w:a,b,c,d=b,a+int(k)*b,d,c+int(k)*d
 return a,b,c,d
def mul(X,Y):
 a,b,c,d=X;e,f,g,h=Y;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def hm(M):
 a,b,c,d=M;return tuple(sorted((a*x+b)/(c*x+d)for x in J))
def hull(w):return hm(mat(w))
L=[]
for i,p in enumerate(M['certs']):
 R=json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p));t=F(R['t']);u,v=R['prefix'];P=R['returns'];A,B=hull(u),hull(v)
 if sum(A)>sum(B):u,v=v,u;A,B=B,A;P=[(b,a)for a,b in P]
 assert G<3+A[0]+B[0]<t<3+A[1]+B[1]<F('4.52173')
 U=mat(u);C=[mat(a)for a,b in P];I=sorted((hm(mul(U,X)),i)for i,X in enumerate(C));codes={I[(len(I)-1)*i//31][1]for i in range(32)};V=[]
 for i in sorted(codes):
  X=mul(U,C[i]);a,b=hm(X)
  while b-a>=F(1,10**22):X=mul(X,C[i]);a,b=hm(X)
  V.append((floor(a*Q),ceil(b*Q)))
 L.append((t,A,B,V))
P0={(floor(F(t)*Q),ceil(F(t)*Q))for t in M['known_rationals']+[str(t)for t,*_ in L[:40]]};I=P0.copy();O=P0.copy();O2=P0.copy();P2={(floor(t*Q),ceil(t*Q))for t,*_ in L[40:]};I|=P2;O2|=P2;safe=0
for i,j in product(range(42),repeat=2):
 t,A,B,V=L[i];s,C,D,U=L[j]
 if not (G<3+A[0]+D[0] and 3+A[1]+D[1]<F('4.52173')):continue
 safe+=1;a,b=floor(s*Q),ceil(s*Q)
 for x,y in V:
  for z,w in U:
   l,r=a+x-w,b+y-z
   if lo<=l<=r<=hi:
    I.add((l,r))
    if i<40 and j<40:O.add((l,r));O2.add((l,r))
def stats(I):
 T=sorted(I);assert T[0]==(lo,lo)and T[-1]==(hi,hi);d=max(max(v-y,z-u)for (y,z),(u,v)in zip(T,T[1:]));M=max(max(v-y,z-u)for(y,z),(u,v)in zip(T,T[1:])if max(z,v)>=hl and min(y,u)<=hh);local=[(a,b)for a,b in T if hl<=a<=b<=hh]
 end=None;n=0
 for a,b in sorted(T,key=lambda x:(x[1],x[0])):
  if end is None or a>end:n+=1;end=b
 end=None;k=0
 for a,b in sorted(local,key=lambda x:(x[1],x[0])):
  if end is None or a>end:k+=1;end=b
 return {'witness_enclosures':len(T),'distinct_lower':n,'max_step':str(F(d,Q)),'max_step_decimal':float(F(d,Q)),'local_enclosures':len(local),'local_distinct_lower':k,'local_max_step':str(F(M,Q)),'local_max_step_decimal':float(F(M,Q))}
print(json.dumps({'levels':len(L),'safe_ordered_pairs':safe,'hole':list(map(str,H)),'two_smallest_denominator_levels':list(map(str,rat)),'old40':stats(O),'old40_plus_two_points':stats(O2),'new42':stats(I)},indent=2))
