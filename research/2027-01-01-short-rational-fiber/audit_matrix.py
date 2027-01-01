from fractions import Fraction as F
from itertools import product
import json,sys
R=json.load(open(sys.argv[1]));t=F(R['t']);u,v=R['prefix'];P=R['returns']
B=['131','2132','2312','2313','3132'];J=(F(5,19),F(19,24))
def mul(X,Y):return tuple(sum(X[2*i+k]*Y[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def tr(X):return X[0],X[2],X[1],X[3]
def mat(w):
 a,b,c,d=1,0,0,1
 for z in w:
  k=int(z);a,b,c,d=b,a+k*b,d,c+k*d
 return a,b,c,d
def app(X,Y):return mul(mul(tr(X),base),Y)
M,N=map(mat,(u,v));base=(0,t.denominator,t.denominator,3*t.denominator-t.numerator);H=app(M,N)
assert H==(8848,5856,4841,-8098)
for a,b in P:
 z=mul(mul(tr(mat(a)),H),mat(b))
 assert z in (H,tuple(-x for x in H))
# independent DFA suffix acceptance, all repeated moves, all cut points.
states=sorted({''}|{w[:i]for w in B for i in range(1,len(w))},key=lambda w:(-len(w),w))
def state(w):return next(x for x in states if w.endswith(x))
def go(s,w):
 for d in w:
  if any((s+d).endswith(b) for b in B):return None
  s=state(s+d)
 return s
for i,w in enumerate((u,v)):
 s=go('',w);assert s is not None and go(s,'2222') is not None
 for a in P:assert go(s,a[i])==s
def hull(w):
 a,b,c,d=mat(w);return sorted((a*x+b)/(c*x+d)for x in J)
legal=lambda w:go('',w) is not None
G=max(3+hull(w[:2][::-1])[1]+hull(w[3:])[1] for w in map(''.join,product('123',repeat=5))if w[2]=='3' and legal(w))
assert G==F(139957,34155)
L,Rh=hull(u[:16]),hull(v[:16]);assert 3+L[0]+Rh[0]>G+F('0.00239')
assert 3+L[1]+Rh[1]<F('4.52173')
assert all(w[:2] in ('11','12','21','22') for w in [u,v])
D=[]
for a,b in P:
 X=mat(a);D.append((X[2]+X[3])**2)
assert 555**63*D[0]<1000**63 and 446**63*D[1]<1000**63 and 555+446>1000
# Both left first symbols differ, so first-level cylinder sets separate.
left=hull(P[0][0][0]);right=hull(P[1][0][0]);assert max(left[0]-right[1],right[0]-left[1])==F(5,43)
print(json.dumps(dict(H=H,det=H[0]*H[3]-H[1]*H[2],left_squared_denominators=D,guard=str(G),loop_lengths=[[len(x)for x in a]for a in P],strict_dimension_lower='1/63'),indent=2))
