"""Find and independently certify a full-spectrum periodic control inside the binary-model hole."""
import itertools, bisect, math, json
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
B=('131','132','231')
def legal(w):return not any(b in w for b in B)
def nominal(w):
 t=.5
 for d in w[::-1]:t=1/(int(d)+t)
 return t
def rays(prefix,n):
 return [(nominal(w),w) for u in itertools.product('123',repeat=n-len(prefix)) if legal(w:=prefix+''.join(u))]
def prod(w):
 a,b,c,d=1,0,0,1
 for x in map(int,w):a,b,c,d=a*x+b,a,c*x+d,c
 return a,b,c,d
def exact(w):
 z=[prod(w[i:]+w[:i]) for i in range(len(w))]
 a,b,c,d=z[0]; tr=a+d; det=a*d-b*c; disc=tr**2-4*det
 assert all(a+d==tr and a*d-b*c==det for a,b,c,d in z)
 index=min(range(len(w)),key=lambda i:z[i][2])
 den=z[index][2]; val=F(disc,den**2)
 # Rational sub-enclosure of the exact binary-model gap, verified below.
 lo,hi=F('4.109999'),F('4.1100008')
 if not lo*lo<val<hi*hi:return
 assert (772644849-lo*187987602)**2<3*9247**2 and 772644849-lo*187987602>0
 assert (hi*563721622-2316807437)**2<3*51337**2 and hi*563721622-2316807437>0
 # Independent cylinder bounds from repeated CF evaluation at endpoints 0 and 1.
 bounds=[]
 for i in range(len(w)):
  v=w[i:]+w[:i]
  def ev(s,t):
   for x in reversed(s):t=1/(int(x)+t)
   return t
  l=[ev((v[1:]+v[0])*6,t) for t in (F(0),F(1))]
  q=[ev((v[-1:0:-1]+v[0])*6,t) for t in (F(0),F(1))]
  bounds.append((int(v[0])+min(l)+min(q),int(v[0])+max(l)+max(q)))
 assert all(x*x<=F(disc,v[2]**2)<=y*y for v,(x,y) in zip(z,bounds))
 assert bounds[index][0]>lo and all(y<hi for x,y in bounds)
 with localcontext() as ctx:
  ctx.prec=28
  print(json.dumps(dict(period=w,center_index=index,trace=tr,det=det,discriminant=disc,denominator=den,
      certified_value=str(D(disc).sqrt()/den),rotation_denominators=[v[2] for v in z],
      inside_exact_binary_model_gap=True)))
 return True
for n in range(7,12):
 for p,q in [('121','211'),('123','222')]:
  R=sorted(rays(q,n));V=[a for a,w in R]
  for a,w in rays(p,n):
   for i in range(bisect.bisect_left(V,1.11-a-5e-6),bisect.bisect_right(V,1.11-a+5e-6)):
    if exact('3'+w+R[i][1][::-1]):raise SystemExit(0)
raise SystemExit(1)
