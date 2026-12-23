"""Independent exact-rational probe of the normalized right-annulus algebra.

This is not a Lean certificate, and does not inspect adoption masks.
"""
import explore_guard as G
from fractions import Fraction as Q
from math import isqrt
import json

def pt(a):return (Q(a),Q(a))
def ad(a,b):return a[0]+b[0],a[1]+b[1]
def su(a,b):return a[0]-b[1],a[1]-b[0]
def mu(a,b):
 z=[x*y for x in a for y in b]
 return min(z),max(z)
def di(a,b):
 assert b[0]>0
 return mu(a,(1/b[1],1/b[0]))
def sc(a,k):return mu(a,pt(k))
def sq(a):
 assert a[0]>0
 return a[0]**2,a[1]**2
def lin(a,b,x):return ad(sc(x,a),pt(b))
def mat(w):
 a,b,c,d=1,0,0,1
 for x in w:
  x=int(x);a,b,c,d=b,a+b*x,d,c+d*x
 return a,b,c,d
def cf(w,x):
 a,b,c,d=mat(w)
 return di(lin(a,b,x),lin(c,d,x))
def root_sqrt(n):
 s=10**65
 l=isqrt(n*s*s)
 assert l*l<n*s*s<(l+1)**2
 return Q(l,s),Q(l+1,s)
V=root_sqrt(49321)
p=sc(ad(pt(-143),V),Q(1,288))
q=sc(su(pt(-143),V),Q(1,288))
diff=sc(V,Q(1,144))
rho=di(pt(1),sq(lin(3456,4381,p)))
P="311131312131"
assert mat(P)==(949,1203,3456,4381)
L="121213321312131";R="131212331312131"
alpha=ad(pt(3),ad(cf(L,p),cf(R,p)))

def constants(h,s,x):
 hA,hB,hC,hD=mat(h);sA,sB,sC,sD=mat(s)
 N,D=lin(sA,sB,x),lin(sC,sD,x)
 A=di(su(N,mu(q,D)),diff)
 B=di(su(mu(p,D),N),diff)
 Dp,Dq=lin(hC,hD,p),lin(hC,hD,q)
 Nq=lin(hA,hB,q)
 base=mu(Dp,A); flavor=mu(Dq,B)
 factor=mu(su(Nq,mu(cf(h,p),Dq)),B)
 return base,flavor,factor

def deriv(h,w,t):
 D0,D1,_=constants(h,w[15:],G.greedy(w,len(w)%2==1))
 return ad(D0,mu(t,D1))

def ends(h,w,t):
 ans=[]
 for wantHi in [False,True]:
  wantMax=(len(w)%2==0)==wantHi
  z=G.greedy(w,wantMax)
  D0,D1,F=constants(h,w[15:],z)
  ans.append(di(F,ad(D0,mu(t,D1))))
 return ans
def blend(a,b,k):return ad(sc(a,1-k),sc(b,k))
zero=pt(0); any_scale=(Q(0),rho[1])

minimum_bin=None; minimum_join=None; previous=None; first=None
for i,(l,r,g,b,t0,t1) in enumerate(G.base[36:81]):
 assert l.startswith(L) and r.startswith(R)
 assert (L+P+l[15:])[-4:]==l[-4:] and (R+P+r[15:])[-4:]==r[-4:]
 lo,hi=Q(51,50)**b,Q(51,50)**(b+1)
 for z in [zero,rho]:
  rat=sq(di(deriv(L,l,z),deriv(R,r,z)))
  margin=min(rat[0]-lo,hi-rat[1])
  assert margin>0,(i,b,'ratio')
  minimum_bin=margin if minimum_bin is None else min(minimum_bin,margin)
 def bound(z):
  l0,l1=ends(L,l,z);r0,r1=ends(R,r,z)
  low,high=ad(l0,r0),ad(l1,r1)
  return blend(low,high,Q(t0-1,32)),blend(low,high,Q(t1+1,32))
 A,B=bound(any_scale)
 assert A[1]<B[0],(i,'reversed')
 if previous:
  margin=min(previous[0]-A[1],B[0]-previous[1])
  assert margin>0,(i,'join')
  minimum_join=margin if minimum_join is None else min(minimum_join,margin)
 else:
  first=A
  a0=bound(rho)[0]
 previous=B
 b0=bound(rho)[1]
 assert B[1]<0,(i,'overshoot')
assert mu(rho,first)[1]<previous[0]
floor=Q('4.5207942258920013776966')
a0,b0=ad(alpha,mu(rho,a0)),ad(alpha,mu(rho,b0))
assert a0[1]<floor<b0[0]
assert a0[0]>Q('4.520790')>Q('4.52078001')
def d(x):
 from decimal import Decimal,localcontext
 with localcontext() as c:
  c.prec=30
  return str(Decimal(x.numerator)/Decimal(x.denominator))
out=dict(roots=45,bin_endpoint_checks=90,strict_adjacent_joins=44,min_bin_margin=d(minimum_bin),
 min_normalized_join_margin=d(minimum_join),scaled_join_margin=d(previous[0]-mu(rho,first)[1]),
 first_overlap_left_margin=d(floor-a0[1]),first_overlap_right_margin=d(b0[0]-floor),
 alpha=list(map(d,alpha)),first_lo=list(map(d,a0)),first_hi=list(map(d,b0)))
print(json.dumps(out,indent=2))
