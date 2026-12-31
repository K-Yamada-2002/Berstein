"""Independent exact quadratic-ring/primitive norm and explicit family checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt
import json,sys,gzip
def mat(w):
 a,b,c,d=1,0,0,1
 for k in w:a,b,c,d=b,a+int(k)*b,d,c+int(k)*d
 return a,b,c,d
def rk_fold(w,k):
 # Coordinates in basis 1,r_k; r_k^2+k*r_k=1.
 a,b=F(0),F(1)
 for d in reversed(w):
  a+=int(d);norm=a*a-k*a*b-b*b;assert norm
  a,b=(a-k*b)/norm,-b/norm
 return a,b
count=0
for n in range(0,9):
 for w in map(''.join,product('123',repeat=n)):
  a,b,c,d=mat(w);eps=a*d-b*c;assert eps==(-1)**n and gcd(c,d)==1
  for k in (1,2,3):
   N=d*d-k*c*d-c*c;assert N
   assert rk_fold(w,k)==(F(-a*c-k*b*c+b*d,N),F(eps,N))
  count+=1
# Finite primitive-norm controls, independent of the analytical proof.
checks=0
inert=[p for p in range(3,257,2)if p%8 in (3,5)and all(p%q for q in range(2,isqrt(p)+1))]
for c in range(257):
 for d in range(1,257):
  if gcd(c,d)!=1:continue
  assert (d*d-c*d-c*c)%2 and (d*d-3*c*d-c*c)%2
  N=d*d-2*c*d-c*c
  assert N%4 and all(N%p for p in inert)
  checks+=1
# Verify the necessary denominator restriction on all certificate pairs,
# using integer continuants rather than the original quadratic fold.
records=0;seen=set();winner=None
for line in (gzip.open(sys.argv[1],'rt') if sys.argv[1].endswith('.gz') else open(sys.argv[1])):
 z=json.loads(line);t=F(z['t']);u,v=z['u'],z['v'];rec=[]
 for w in (u,v):
  a,b,c,d=mat(w);assert gcd(c,d)==1
  N=d*d-2*c*d-c*c;eps=a*d-b*c
  assert N%t.denominator==0
  rec.append(F(eps,N))
 assert sum(rec)==0
 den=t.denominator;odd=den//2 if den%2==0 else den
 assert odd%2 and odd%8 in (1,7)
 records+=1;seen.add(t)
 if winner is None or den>winner['den']:winner=z
# Factor the maximum denominator as an additional control.
def factor(n):
 out=[];p=2
 while p*p<=n:
  if n%p==0:
   k=0
   while n%p==0:n//=p;k+=1
   out.append([p,k])
  p=3 if p==2 else p+2
 if n>1:out.append([n,1])
 return out
fact=factor(winner['den']);assert all(p==2 and k<=1 or p%8 in (1,7)for p,k in fact)
# The explicit conjugate family.
B=('131','2132','2312','2313','3132')
def legal(w):return not any(b in w for b in B)
assert rk_fold('31',2)==(F(5,17),F(-1,17))
assert rk_fold('23',2)==(F(7,17),F(1,17))
Q=10**80
r=isqrt(13*Q*Q);L=F(r,Q);U=F(r+1,Q);p=((L-3)/2,(U-3)/2)
r=isqrt(2*Q*Q);L=F(r,Q);U=F(r+1,Q)
x=(F(6,17)-U/17,F(6,17)-L/17)
y=(F(6,17)+L/17,F(6,17)+U/17)
def hbound(z):
 vals=[(a-b)/(a+3+b)for a in z for b in p]
 return min(vals),max(vals)
hx,hy=hbound(x),hbound(y)
assert F(-1,100)<hx[0]<hx[1]<0 and F(3,100)<hy[0]<hy[1]<F(4,100)
target=((16-(2*p[1]+3))/3,(16-(2*p[0]+3))/3)
lastden=0;family=[]
for n in range(1,51):
 w='11'+'3'*n;u,v=w+'31',w+'23'
 assert legal(u+'2222')and legal(v+'2222')
 a,b,c,d=mat(w);A=2*c*c+12*c*d+17*d*d;B0=4*a*c+12*(a*d+b*c)+34*b*d
 C0=2*a*a+12*a*b+17*b*b
 assert B0*B0-4*A*C0==8
 q=F(B0,A);r1,b1=rk_fold(u,2);r2,b2=rk_fold(v,2)
 assert b1+b2==0 and r1+r2==q
 t=3+q
 assert F('4.116')<t<F('4.133')
 assert t.denominator==A//(2 if d%2==0 else 1)
 assert t.denominator>=34*9**n and t.denominator>lastden
 lastden=t.denominator
 assert (t<target[0])if n%2 else (t>target[1])
 if n in (1,2,5,11,50):family.append(dict(n=n,t=str(t),den=t.denominator))
 if n==11:assert t==F(winner['t'])

# Companion families using constant backgrounds 1 and 3.
companions=[]
for k,u0,v0,A0,B0,C0 in ((1,'3','12',5,5,1),(3,'21','111',13,13,3)):
 a1,b1=rk_fold(u0,k);a2,b2=rk_fold(v0,k)
 assert (a2,b2)==(a1-k*b1,-b1)
 assert a1+a2==F(B0,A0)
 vals=[]
 for n in range(2,51):
  w='11'+'3'*n;u=w+u0;v=w+v0
  assert all(legal(z+str(k)*4)and legal(z+str(k)*4+'2222')for z in (u,v))
  a,b,c,d=mat(w)
  A=C0*c*c+B0*c*d+A0*d*d
  Bform=2*C0*a*c+B0*(a*d+b*c)+2*A0*b*d
  C=C0*a*a+B0*a*b+A0*b*b
  assert Bform*Bform-4*A*C==B0*B0-4*A0*C0==A0
  x1,y1=rk_fold(u,k);x2,y2=rk_fold(v,k)
  t=3+F(Bform,A);assert x1+x2==t-3 and y1+y2==0
  assert F('4.116')<t<F('4.133')and t.denominator>=4*9**n
  if n in (2,11,50):vals.append(dict(n=n,t=str(t),den=t.denominator))
 companions.append(dict(k=k,values=vals))

# All literal suffix states and common trace bridge.
states={v[:i]for v in B for i in range(len(v))}
bridge_checks=0
for state in states:
 pad='3'if state in ('213','313')else '1'if state=='231'else ''
 assert legal(state+pad+'2222')
 for end in ('31','23'):
  assert legal(state+pad+'22221133'+end+'2222');bridge_checks+=1
print(json.dumps(dict(words_per_k=count,k_values=3,primitive_norm_controls=checks,
 inert_primes_tested=inert,certificate_rows=records,distinct_values=len(seen),
 max_denominator_factorization=fact,explicit_family_n_checked=50,
 family_rows=family,companion_families=companions,trace_bridge_checks=bridge_checks,hx_in=['-0.01','0'],hy_in=['0.03','0.04']),indent=2))
