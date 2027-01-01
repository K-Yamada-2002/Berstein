from fractions import Fraction as F
from itertools import product,combinations
import json,sys
R=json.load(open(sys.argv[1]));t=F(R['t']);assert t==F(41001,10000)
u,v=R['prefix'];P=R['returns'];J=(F(5,19),F(19,24));B=('131','2132','2312','2313','3132')
assert len(P)==5
def legal(w):return not any(b in w for b in B)
def recur(H,w,left):
 for z in w:
  a,b,c,d=H;k=int(z)
  H=(c,d,a+k*c,b+k*d)if left else(b,a+k*b,d,c+k*d)
 return H
H=recur(recur((0,t.denominator,t.denominator,3*t.denominator-t.numerator),u,True),v,False)
assert abs(H[0]*H[3]-H[1]*H[2])==t.denominator**2
for l,r in P:assert recur(recur(H,l,True),r,False) in (H,tuple(-x for x in H))
seams=pads=0
for i,stem in enumerate((u,v)):
 loops=[w[i]for w in P];assert stem[:2] in ('11','12','21','22')
 assert all(legal(s) for s in [stem]+loops)
 for a in [stem]+loops:
  assert legal(a[-3:]+'2222');pads+=1
  for b in loops:
   assert legal(a[-3:]+b[:3]);seams+=1
def bounds(w):
 a,b=J
 for k in reversed(w):a,b=1/(int(k)+b),1/(int(k)+a)
 return a,b
windows=[w for w in map(''.join,product('123',repeat=5))if w[2]=='3'and legal(w)]
assert len(windows)==60
guard=max(3+bounds(w[:2][::-1])[1]+bounds(w[3:])[1]for w in windows);assert guard==F(139957,34155)
lo=3+bounds(u[:16])[0]+bounds(v[:16])[0];hi=3+bounds(u[:16])[1]+bounds(v[:16])[1]
assert F('4.082')<guard<lo<t<hi<F('4.52173')
assert lo-guard>F('0.00239')
# Explicit positive gap between complete loop cylinders in J.
h=[bounds(w[0])for w in P]
gap=min(max(a[0]-b[1],b[0]-a[1])for a,b in combinations(h,2));assert gap>0
def denom(w):
 c,d=0,1
 for k in w:c,d=d,c+int(k)*d
 return (19*c+24*d)**2
D=[denom(w[0])for w in P];Z=R['weights'];Q=R['weight_denominator'];k=R['dimension_denominator']
assert k==34 and len(Z)==len(P) and sum(Z)>Q
assert all(z**k*d<Q**k*24**2 for z,d in zip(Z,D))
print(json.dumps(dict(H=H,returns=len(P),loop_lengths=[list(map(len,w))for w in P],seams=seams,all2_cuts=pads,guard=str(guard),min_left_loop_gap=str(gap),left_derivative_inverse_numerators=D,derivative_denominator=24**2,weights=Z,weight_denominator=Q,strict_dim_lower='1/34'),indent=2))
