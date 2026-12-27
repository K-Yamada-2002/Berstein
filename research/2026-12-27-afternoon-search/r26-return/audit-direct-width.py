"""Independent exact identity and outward bounds for direct width.
Includes very small length12 cylinders and uncertain hull endpoints."""
from fractions import Fraction as F
import random,json
r=random.Random(27122026); ntest=2000; near=0
for k in range(ntest):
 q=F(r.randint(100,900),1000)
 # Choose arbitrary parent coordinate hull containing all tested images by
 # using [1/5,4/5] with small outward uncertainty near rational values.
 m,M=F(1,5),F(4,5)
 u=F(r.randint(250,500),1000);v=F(r.randint(600,790),1000)
 tiny=F(1,2**40); eps=[F(r.randint(1,7),8)*tiny for _ in range(4)]
 ml,mh=m-eps[0],m+eps[0];Ml,Mh=M-eps[1],M+eps[1];ul,uh=u-eps[2],u+eps[2];vl,vh=v-eps[3],v+eps[3]
 n=r.randint(1,12);a,b,c,d=1,0,0,1
 for _ in range(n):
  x=r.randint(1,3);a,b,c,d=b,a+x*b,d,c+x*d
 assert abs(a*d-b*c)==1
 f=lambda z:F(a*z+b,c*z+d)
 normal=lambda x:(x-m)*(1+q*M)/((M-m)*(1+q*x))
 fw=abs(normal(f(v))-normal(f(u)))
 C=lambda z:(c+q*a)*z+d+q*b
 direct=(v-u)*(1+q*m)*(1+q*M)/((M-m)*C(u)*C(v))
 assert fw==direct
 lo=(vl-uh)*(1+q*ml)*(1+q*Ml)/((Mh-ml)*C(uh)*C(vh))
 hi=(vh-ul)*(1+q*mh)*(1+q*Mh)/((Ml-mh)*C(ul)*C(vl))
 assert 0<lo<=direct<=hi
 near+=direct<F(1,2**40)
print(json.dumps(dict(tests=ntest,below_dyadic40=near,status='pass')))
# Deterministic narrow cylinder well below the old 2^-40 endpoint unit.
q=F(7,10);m=F(1,5);M=F(4,5);u=F(1,3);v=u+F(1,10**5)
a,b,c,d=1,0,0,1
for _ in range(12):a,b,c,d=b,a+3*b,d,c+3*d
f=lambda z:F(a*z+b,c*z+d);C=lambda z:(c+q*a)*z+d+q*b
normal=lambda x:(x-m)*(1+q*M)/((M-m)*(1+q*x))
w=abs(normal(f(v))-normal(f(u)))
assert 0<w<F(1,2**40) and w==(v-u)*(1+q*m)*(1+q*M)/((M-m)*C(u)*C(v))
print(json.dumps(dict(narrow_control=str(w),approx=float(w),status='pass')))
