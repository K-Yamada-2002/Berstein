from fractions import Fraction as F
from itertools import product,combinations
import json,sys
R=json.load(open(sys.argv[1]));t=F(R['t']);u,v=R['prefix'];P=R['returns'];J=(F(5,19),F(19,24));B=['131','2132','2312','2313','3132']
def mul(X,Y):return tuple(sum(X[2*i+k]*Y[2*k+j] for k in range(2))for i in range(2)for j in range(2))
def tr(X):return X[0],X[2],X[1],X[3]
def mat(w):
 # Independent multiplication ordered from the reverse end.
 a,b,c,d=1,0,0,1
 for z in reversed(w):
  k=int(z);a,b,c,d=c,d,a+k*c,b+k*d
 return a,b,c,d
H=mul(mul(tr(mat(u)),(0,t.denominator,t.denominator,3*t.denominator-t.numerator)),mat(v))
assert abs(H[0]*H[3]-H[1]*H[2])==t.denominator**2
for p,q in P:assert mul(mul(tr(mat(p)),H),mat(q))in (H,tuple(-x for x in H))
states=sorted({''}|{w[:i]for w in B for i in range(1,len(w))},key=lambda w:(-len(w),w))
def go(s,w):
 for d in w:
  if any((s+d).endswith(b)for b in B):return None
  s=next(x for x in states if (s+d).endswith(x))
 return s
for i,z in enumerate((u,v)):
 assert z[:2]in ('11','12','21','22')
 s=go('',z);assert s is not None and go(s,'2222')is not None
 for p in P:assert go(s,p[i])==s
# Instead of comparing complete loop interval image endpoints, verify
# the first distinct digits of every pair and the common-prefix contraction.
indices=[]
for a,b in combinations([w[0]for w in P],2):
 j=next(i for i,(x,y)in enumerate(zip(a,b))if x!=y)
 indices.append(j)
 assert j<min(len(a),len(b))
def hull(w):
 a,b,c,d=mat(w);return sorted((a*x+b)/(c*x+d)for x in J)
digit_gap=min(hull(str(i))[0]-hull(str(i+1))[1]for i in (1,2));assert digit_gap>0
# common prefix has length <= max(indices), each derivative >= 4^-2.
gap= digit_gap/F(16**max(indices));assert gap>0
G=max(3+hull(w[:2][::-1])[1]+hull(w[3:])[1]for w in map(''.join,product('123',repeat=5))if w[2]=='3' and go('',w)is not None)
assert G==F(139957,34155)
assert 3+hull(u[:16])[0]+hull(v[:16])[0]>G+F('0.00239')
assert 3+hull(u[:16])[1]+hull(v[:16])[1]<F('4.52173')
D=[(19*mat(w[0])[2]+24*mat(w[0])[3])**2 for w in P]
Z=[34277,22394,17782,14210,11731]
assert R['weights']==Z and sum(Z)>100000 and all(z**34*d<100000**34*24**2 for z,d in zip(Z,D))
print(json.dumps(dict(H=H,det=H[0]*H[3]-H[1]*H[2],left_derivative_inverse_numerators=D,derivative_denominator=24**2,first_differing_digit_positions=indices,left_loop_gap_lower=str(gap),guard=str(G),strict_dim_lower='1/34'),indent=2))
