"""Second independent audit by direct bilinear recurrences and literal seams."""
from fractions import Fraction as F
from itertools import product
import json,sys
R=json.load(open(sys.argv[1]));t=F(R['t']);assert t==F(41001,10000)
u,v=R['prefix'];p,q=R['returns'][0];r,s=R['returns'][1]
B=('131','2132','2312','2313','3132')
J=F(5,19),F(19,24)
def legal(w):return not any(b in w for b in B)
def recurrence(H,w,side):
 for c in w:
  a,b,d,e=H;k=int(c)
  H=(d,e,a+k*d,b+k*e) if side==0 else (b,a+k*b,e,d+k*e)
 return H
H=recurrence(recurrence((0,10000,10000,-11001),u,0),v,1)
assert H==(-9867,-6458,-6458,5908)
for a,b in ((p,q),(r,s)):
 h=recurrence(recurrence(H,a,0),b,1)
 assert h in (H,tuple(-x for x in H))
# Independent literal seam proof of arbitrary concatenations:
# maximum forbidden length 4; all pieces length >=3; every
# boundary-crossing word lies in last3+first3.
seams=0;pads=0
for stem,loops in ((u,(p,r)),(v,(q,s))):
 assert stem[:2] in ('11','12','21','22')
 assert all(legal(w)for w in (stem,*loops))
 for w in (stem,*loops):
  assert legal(w[-3:]+'2222');pads+=1
  for z in loops:
   assert legal(w[-3:]+z[:3]);seams+=1
# For each of the two arm languages all 6 possible stem/return
# or return/return seams are valid, and all three terminal
# states can be followed directly by a tail of all 2s.
def hull(w):
 a,b,c,d=1,0,0,1
 for k in w:a,b,c,d=b,a+int(k)*b,d,c+int(k)*d
 return sorted((a*x+b)/(c*x+d)for x in J)
guard=max(3+hull(w[:2][::-1])[1]+hull(w[3:])[1]
 for w in map(''.join,product('123',repeat=5))if w[2]=='3' and legal(w))
assert guard==F(139957,34155)
U,V=hull(u),hull(v);central=[3+U[0]+V[0],3+U[1]+V[1]]
assert F('4.082')<guard<central[0]<t<central[1]<F('4.52173')
# This checks the entire independent continuation rectangle,
# including all mixed loops and all finite all-2 truncations.
margins=[central[0]-guard,central[1]-central[0]]
assert margins[0]>F('0.00239')
def cd(w):
 c,d=0,1
 for k in w:c,d=d,c+int(k)*d
 return c,d
bounds=[(sum(cd(w))**2).bit_length()for w in (p,q,r,s)]
assert max(bounds)==11388
assert p[0]=='2' and r[0]=='3'
sep=hull('2')[0]-hull('3')[1]
assert sep==F(215,4154)>0
print(json.dumps(dict(H=H,paired_returns_verified=2,direct_legal_seams=seams,all2_pad_positions=pads,
 guard_bound=str(guard),all_independent_stems_rectangle_guard=True,guard_margin_gt='0.00239',
 central_rectangle_inside_support_range=True,first_digit_gap=str(sep),derivative_exponents=bounds,
 max_exponent=max(bounds)),indent=2))
