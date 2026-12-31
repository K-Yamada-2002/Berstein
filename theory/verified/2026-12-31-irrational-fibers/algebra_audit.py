"""Exact symbolic and finite CF controls for the two algebraic proofs."""
from collections import defaultdict
from itertools import product
import json

# Sparse integral polynomials in (a,b,c,d,e,f,g,h,s).
NV=9
ZERO=(0,)*NV
def constant(c):return {ZERO:c}if c else {}
def variable(i):
 e=list(ZERO);e[i]=1;return {tuple(e):1}
def add(*xs):
 out=defaultdict(int)
 for x in xs:
  for k,v in x.items():out[k]+=v
 return {k:v for k,v in out.items()if v}
def neg(x):return {k:-v for k,v in x.items()}
def mul(x,y):
 out=defaultdict(int)
 for a,b in product(x.items(),y.items()):
  u,v=a;k,l=b;out[tuple(c+d for c,d in zip(u,k))]+=v*l
 return {k:v for k,v in out.items()if v}
def mat(X,Y):
 a,b,c,d=X;e,f,g,h=Y
 return add(mul(a,e),mul(b,g)),add(mul(a,f),mul(b,h)),add(mul(c,e),mul(d,g)),add(mul(c,f),mul(d,h))
def tr(M):a,b,c,d=M;return a,c,b,d
def det(M):a,b,c,d=M;return add(mul(a,d),neg(mul(b,c)))
def coeff_s(x,n):
 return {k[:-1]+(0,):v for k,v in x.items()if k[-1]==n}
a,b,c,d,e,f,g,h,s=map(variable,range(NV))
O,I=constant(0),constant(1)
R=neg(I),s,O,I
G=a,b,c,d
C=mat(mat(R,G),R)
expected=(add(a,neg(mul(c,s))),add(mul(c,mul(s,s)),mul(add(d,neg(a)),s),neg(b)),neg(c),add(mul(c,s),d))
assert C==expected and det(C)==det(G)
assert coeff_s(C[3],1)==c and coeff_s(C[1],1)==add(d,neg(a))
A=a,b,c,d;B=e,f,g,h
K=O,I,I,neg(s)
H=mat(mat(tr(A),K),B)
# Independent exact extraction of the rank-one coefficient.
assert tuple(neg(coeff_s(x,1)) for x in H)==(mul(c,g),mul(c,h),mul(d,g),mul(d,h))
assert det(H)==neg(mul(det(A),det(B)))

# Numerical integer matrices, independent direct CF products.
def mm(X,Y):
 a,b,c,d=X;e,f,g,h=Y
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def cf(w):
 M=(1,0,0,1)
 for d in w:M=mm(M,(0,1,1,int(d)))
 return M
def dd(M):a,b,c,d=M;return a*d-b*c
def check_word(w):
 m=cf(w);a,b,c,d=m;trace=a+d;D=dd(m)
 assert D==(-1)**len(w)
 assert D==1 and trace>=3 or D==-1 and trace>0
 assert 1-trace+D!=0 and 1+trace+D!=0
 return m
count=0
for n in range(1,10):
 for w in product('123',repeat=n):
  m=check_word(w);prior=cf(w[:-1]);assert m[2]+m[3]>prior[2]+prior[3];count+=1

# Concrete rational control from the earlier 4.1 example:
# prefixes 121 / 212 and period 22211 / 21122 realize x+y=11/10.
H=mm(mm(tr(cf('121')),(0,10,10,-11)),cf('212'))
out=mm(mm(tr(cf('22211')),H),cf('21122'))
assert out==H or out==tuple(-v for v in H)

# Concrete irrational control: both all-2 arms realize 2(sqrt2-1).
# Although the pair can be recognized by a one-state loop, its
# residual projective matrix never repeats. The coefficient
# of sqrt2 suffices to reject proportional return.
P=cf('2')
H1=(0,0,0,-2)
out=mm(mm(tr(P),H1),P)
assert out!=H1 and out!=tuple(-x for x in H1)
# Verify exponential growth in the conjugate embedding along an
# actual balanced prefix path for the irrational singleton.
from math import isqrt
from fractions import Fraction as F
den=10**100; r=isqrt(2*den*den); z=(F(r,den),F(r+1,den))
u=v='';max_real=F(0)
for N in range(81):
 A=cf(u);B=cf(v);du,dv=A[3],B[3]
 assert max(du,dv)<=3*min(du,dv)
 E0=mm(mm(tr(A),(0,1,1,2)),B)[3]
 E1=mm(mm(tr(A),(0,0,0,-2)),B)[3]
 real=sorted(E0+E1*x for x in z);conj=sorted(E0-E1*x for x in z)
 max_real=max(max_real,*map(abs,real))
 assert max_real<=6
 assert 4*(du*dv)**2>=2**N
 assert conj[0]>=4*z[0]*du*dv-6
 if du<=dv:u+='2'
 else:v+='2'
print(json.dumps(dict(symbolic_conjugation=True,symbolic_rank_one=True,
 words_tested=count,rational_sum_11_over_10_return=True,
 rational_example={"prefix":["121","212"],"period":["22211","21122"],"matrix":H},irrational_singleton_control=True,
 irrational_coefficient_before=H1,irrational_coefficient_after=out,
 embedding_control=dict(digits=N,continuant_product=du*dv,real_abs_upper=str(max_real),conjugate_lower_integer=conj[0].numerator//conj[0].denominator)),indent=2))
