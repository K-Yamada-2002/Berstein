"""Independent proof replay: exact Fraction continued fractions and rational sqrt brackets."""
from fractions import Fraction as F
from math import isqrt
from decimal import Decimal,localcontext
import json,sys
Q=10**70
SQ2=isqrt(2*Q*Q); SQ3=isqrt(3*Q*Q)
TW=F(SQ2-Q,Q),F(SQ2+1-Q,Q)
BI=F(SQ3-Q,2*Q),F(SQ3+1-Q,Q)
def interval(w,t):
 a,b=t
 for d in reversed(w):
  a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def center(u,v,t=TW):
 a,b=interval(u,t);c,d=interval(v,t)
 return 3+a+c,3+b+d
def radical(r):
 a,b=map(F,r)
 return sorted((a+b*F(SQ3,Q),a+b*F(SQ3+1,Q)))
def decimal(x):
 with localcontext()as c:
  c.prec=90;return str(Decimal(x.numerator)/Decimal(x.denominator))
N=int(sys.argv[1])
a,b=F('4.126042578828871934175946987579'),F('4.126042578828871934175946993742')
# Pin the known maximal F<=6 gap's endpoints, independently evaluating
# their recorded exact expressions with a directed rational sqrt(3).
a0=radical(["9924380753571668128856177913040310261194695664297/2405302554194335400404770704388964238524219390706","-19431185731365538759675049/7215907662583006201214312113166892715572658172118"])
b0=radical(["31937278142333091820705900840236699606388789447641/7740414097083338391263125163633004545516522676997","5674490966985483992449978/7740414097083338391263125163633004545516522676997"])
assert a0[1]<a<b<b0[0]
max_other=F(0);max_gap=F(0);pr=a0
guard_min=F(10);max_depth=0;count=0
for i,line in enumerate(open(sys.argv[2])):
 row=json.loads(line);assert i==row['i'] and i<N
 u,v=row['left'],row['right'];assert u.startswith('221213212121') and v.startswith('122123312111')
 assert not set(u+v)-set('123') and not set(u[7:]+v[7:])-set('12')
 w=u[::-1]+'3'+v;assert not any(k in w for k in ['3132','2313'])
 c=center(u,v)
 l,h=a+(b-a)*i/N,a+(b-a)*(i+1)/N
 assert l<c[0]<c[1]<h
 for j,d in enumerate(w):
  if d=='3' and j!=len(u):
   x=center(w[:j][::-1],w[j+1:])[1];assert x<c[0]
   max_other=max(max_other,x)
 guard_min=min(guard_min,c[0]-max_other)
 max_gap=max(max_gap,c[1]-pr[0]);pr=c;count+=1;max_depth=max(max_depth,len(u),len(v))
assert count==N
max_gap=max(max_gap,b0[1]-pr[0])
print(json.dumps(dict(witnesses=N,span=[str(a),str(b)],radius=7,
 gap_width_upper=decimal(b0[1]-a0[0]),bin_width=decimal((b-a)/N),maximum_classical_gap_upper=decimal(max_gap),strict_guard_margin_lower=decimal(guard_min),max_noncentral_height_upper=decimal(max_other),maximum_prefix=max_depth),indent=2))
