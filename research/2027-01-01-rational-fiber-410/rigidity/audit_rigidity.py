from fractions import Fraction as F
from itertools import product
from math import gcd
import json,gzip,sys
J=(F(5,19),F(19,24))
def mm(A,B):
 a,b,c,d=A;e,f,g,h=B;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def tr(A):a,b,c,d=A;return a,c,b,d
def mat(w):
 A=(1,0,0,1)
 for k in w:A=mm(A,(0,1,1,int(k)))
 return A
def hull(w):
 a,b,c,d=mat(w);return tuple(sorted((a*x+b)/(c*x+d)for x in J))
def rank(A):
 A=[list(map(F,r))for r in A];r=0
 for j in range(4):
  k=next((k for k in range(r,len(A))if A[k][j]),None)
  if k is None:continue
  A[r],A[k]=A[k],A[r];q=A[r][j];A[r]=[x/q for x in A[r]]
  for k in range(r+1,len(A)):
   if A[k][j]:A[k]=[x-A[k][j]*y for x,y in zip(A[k],A[r])]
  r+=1
 return r
E=[tuple(1 if i==j else 0 for j in range(4))for i in range(4)];out=[]
for p in sys.argv[1:]:
 R=json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p));t=F(R['t']);u,v=R['prefix'];H=mm(mm(tr(mat(u)),(0,t.denominator,t.denominator,3*t.denominator-t.numerator)),mat(v));assert gcd(*H)==1 and abs(H[0]*H[3]-H[1]*H[2])==t.denominator**2
 P=R['returns'][:2];assert len(P)==2
 A,B=sorted(hull(w[0])for w in P);assert A[1]<B[0]
 V=[mat(w[1])for w in P];U=[mat(w[0])for w in P];V2=[mm(x,x)for x in V];assert mm(*V2)!=mm(V2[1],V2[0])
 signs=[]
 for a,b in zip(U,V):
  h=mm(mm(tr(a),H),b);assert h==H or h==tuple(-x for x in H);signs.append(1 if h==H else -1)
 ranks=[]
 for eps in product((1,-1),repeat=2):
  rows=[]
  for a,b,s in zip(U,V,eps):
   cols=[tuple(y-s*x for x,y in zip(e,mm(mm(tr(a),e),b)))for e in E]
   rows.extend(zip(*cols))
  r=rank(rows);assert r==(3 if tuple(signs)==eps else 4);ranks.append([eps,r])
 out.append({'file':p,'t':str(t),'literal_returns':P,'residual':H,'signs':signs,'ranks':ranks})
print(json.dumps(out,indent=2))
