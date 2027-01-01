from fractions import Fraction as F
from itertools import product
from pathlib import Path
import gzip,json,sys,heapq,time
M=json.load(open(sys.argv[1]));J=(F(5,19),F(19,24));G=F(139957,34155);W=(F(41,10),F(2051,500));Q=10**18;S=10**10;K=int(sys.argv[2])if len(sys.argv)>2 else 32
floor=lambda x:x.numerator//x.denominator
ceil=lambda x:-floor(-x)
def read(p):return json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p))
def mat(w):
 a,b,c,d=1,0,0,1
 for k in w:a,b,c,d=b,a+int(k)*b,d,c+int(k)*d
 return a,b,c,d
def hm(X):
 a,b,c,d=X;return tuple(sorted((a*x+b)/(c*x+d)for x in J))
def mul(X,Y):
 a,b,c,d=X;e,f,g,h=Y;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def hull(w):return hm(mat(w))
def merge(I):
 U=[]
 for a,b in sorted(I):
  if U and a<=U[-1][1]:U[-1]=(U[-1][0],max(U[-1][1],b))
  else:U.append((a,b))
 return U
def gaps(I):
 a,b=map(lambda x:int(x*S),W);out=[];z=a
 for x,y in I:
  if y<a or x>b:continue
  x=max(x,a);y=min(y,b)
  if z<x:out.append((z,x))
  z=max(z,y)
 if z<b:out.append((z,b))
 return out
def chain(I):
 I=sorted(I);a,b=map(lambda x:int(x*Q),W);assert I[0]==(a,a) and I[-1]==(b,b)
 d,pair=max((max(v-y,z-u),((y,z),(u,v)))for (y,z),(u,v)in zip(I,I[1:]))
 end=None;n=0
 for y,z in sorted(I,key=lambda x:(x[1],x[0])):
  if end is None or y>end:n+=1;end=z
 return {'witness_enclosures':len(I),'distinct_lower':n,'max_step':str(F(d,Q)),'max_step_decimal':float(F(d,Q)),'max_step_witness_enclosures':pair}
# Keep old families fixed, add bulk-family entries and all 30 already verified rationals to every baseline.
L=[]
for k,p in enumerate(M['certs']):
 r=read(p);t=F(r['t']);u,v=r['prefix'];P=r['returns'];A,B=hull(u),hull(v)
 if sum(A)>sum(B):u,v=v,u;A,B=B,A;P=[(b,a)for a,b in P]
 assert G<3+A[0]+B[0]<t<3+A[1]+B[1]<F('4.52173')
 U=mat(u);C=[mat(a)for a,b in P];I=sorted((hm(mul(U,X)),i)for i,X in enumerate(C))
 H=merge((floor(a*S),ceil(b*S))for (a,b),i in I)
 codes={I[(len(I)-1)*i//(K-1)][1]for i in range(K)};V=[]
 for i in sorted(codes):
  X=mul(U,C[i]);lo,hi=hm(X)
  while hi-lo>=F(1,10**22):X=mul(X,C[i]);lo,hi=hm(X)
  V.append((floor(lo*Q),ceil(hi*Q)))
 L.append((t,A,B,H,V));print('family',k,str(t),len(P),len(H),len(V),file=sys.stderr,flush=True)
P0={(floor(F(t)*Q),ceil(F(t)*Q))for t in M['known_rationals']+[str(t)for t,*_ in L]};I=P0.copy();old=P0.copy();mid=P0.copy();Hsafe=[];Hall=[];safe=[]
lo,hi=map(lambda x:int(x*Q),W);loS,hiS=map(lambda x:int(x*S),W)
for i,j in product(range(len(L)),repeat=2):
 t,A,B,H,V=L[i];s,C,D,U,X=L[j];good=G<3+A[0]+D[0] and 3+A[1]+D[1]<F('4.52173')
 # Merge each ordered pair locally then union with accumulated hulls. Integer exact outward rounding.
 a,b=floor(s*S),ceil(s*S);R=merge((max(loS,a+x-w),min(hiS,b+y-z))for x,y in H for z,w in U if a+x-w<=hiS and b+y-z>=loS)
 Hall=merge(Hall+R)
 if not good:continue
 Hsafe=merge(Hsafe+R);safe.append((i,j));a,b=floor(s*Q),ceil(s*Q)
 for x,y in V:
  for z,w in X:
   l,r=a+x-w,b+y-z
   if lo<=l<=r<=hi:
    I.add((l,r))
    if i<13 and j<13:old.add((l,r))
    if i<15 and j<15:mid.add((l,r))
 if j==len(L)-1:print('left done',i,'witnesses',len(I),'union',len(Hall),file=sys.stderr,flush=True)
G1=gaps(Hsafe);G2=gaps(Hall);q1=max(G1,key=lambda x:x[1]-x[0],default=(0,0));q2=max(G2,key=lambda x:x[1]-x[0],default=(0,0));out={'families':len(L),'samples_per_family':K,'known_rational_points':len(P0),'safe_pairs':len(safe),'all_pairs':len(L)**2,'point_only_13_families':chain(old),'point_only_15_families':chain(mid),'all_families':chain(I),'safe_outer_gaps':len(G1),'all_outer_gaps':len(G2),'safe_largest_gap':[str(F(x,S))for x in q1],'all_largest_gap':[str(F(x,S))for x in q2],'rounded_scale':S,'witness_scale':Q}
print(json.dumps(out,indent=2))
