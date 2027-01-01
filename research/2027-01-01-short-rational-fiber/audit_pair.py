from fractions import Fraction as F
from itertools import product
import json,sys
R=json.load(open(sys.argv[1]));t=F(R['t']);assert t==F(41001,10000)
u,v=R['prefix'];p,q=R['returns'][0];r,s=R['returns'][1]
B=('131','2132','2312','2313','3132');J=F(5,19),F(19,24)
def legal(w):return not any(b in w for b in B)
def recur(H,w,side):
 for z in w:
  a,b,c,d=H;k=int(z)
  H=(c,d,a+k*c,b+k*d) if side==0 else (b,a+k*b,d,c+k*d)
 return H
H=recur(recur((0,t.denominator,t.denominator,3*t.denominator-t.numerator),u,0),v,1)
assert abs(H[0]*H[3]-H[1]*H[2])==t.denominator**2
for a,b in R['returns']:
 h=recur(recur(H,a,0),b,1)
 assert h in (H,tuple(-x for x in H))
def hull(w):
 a,b=J
 for z in reversed(w):a,b=1/(int(z)+b),1/(int(z)+a)
 return [a,b]
seams=0;pads=[]
for stem,loops in ((u,(p,r)),(v,(q,s))):
 assert stem[:2] in ('11','12','21','22')
 assert all(legal(w) for w in (stem,*loops))
 for w in (stem,*loops):
  pad=next((z for z in ('','1','2','3','11','12','21','22') if legal(w[-3:]+z+'2222')),None)
  assert pad is not None
  pads.append(pad)
  for z in loops:
   assert legal(w[-3:]+z[:3]);seams+=1
guard=max(3+hull(w[:2][::-1])[1]+hull(w[3:])[1] for w in map(''.join,product('123',repeat=5)) if w[2]=='3' and legal(w))
assert guard==F(139957,34155)
U,V=hull(u[:16]),hull(v[:16]);central=[3+U[0]+V[0],3+U[1]+V[1]]
assert F('4.082')<guard<central[0]<t<central[1]<F('4.52173')
assert central[0]-guard>F('0.00239')
def cd(w):
 c,d=0,1
 for k in w:c,d=d,c+int(k)*d
 return c,d
denoms=[sum(cd(w))**2 for w in (p,q,r,s)]
bounds=[z.bit_length()for z in denoms]
assert p[0]!=r[0] or q[0]!=s[0]
left=hull(p[0]);right=hull(r[0]);sep=max(left[0]-right[1],right[0]-left[1]);assert sep>0
# More precise dimension bound via a two-branch mass distribution:
# If m_i > z_i/2^k, with z_i rational, weights z_i/(sum z) give
# dim >= 1/h if z_i^h <= m_i, and z1+z2>1, where m_i=(c+d)^-2.
# Choose rational weights z_i, try integer h.
dim=None
for h in range(1,max(bounds)+1):
 for a in range(1,1000):
  # z1+z2=1001/1000 > 1
  b=1001-a
  if a**h*denoms[0]<1000**h and b**h*denoms[2]<1000**h:
   dim=[h,a,b];break
 if dim:break
assert dim
print(json.dumps(dict(H=H,paired_returns_verified=2,direct_legal_seams=seams,padding=pads,guard_bound=str(guard),guard_margin_gt='0.00239',central_rectangle_inside_support_range=True,first_digit_gap=str(sep),derivative_exponents=bounds,dimension_mass_bound=dict(denominator=1000,h=dim[0],z1=dim[1],z2=dim[2]),period_lengths=[len(p),len(q),len(r),len(s)]),indent=2))
