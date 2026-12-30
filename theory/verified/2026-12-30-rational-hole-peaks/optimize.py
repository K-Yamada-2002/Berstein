from math import gcd
from fractions import Fraction as F
import search,json
def rows(t,N):
 out=[]
 domain=[(1,F(0),F(0))]
 for q in range(2,N):
  for a in range(1,q//2+1):
   if gcd(a,q)==1 and F(a,q)>F(21,100):
    domain.append((q,F(a,q),F(a,q)))
 domain.extend((N,F(i,1000),F(i+1,1000)) for i in range(210,500))
 for q,l,h in domain:
  w,D=search.best(t,q,float(l),float(h),1)
  v,E=search.best(t,q,float(1-h),float(1-l),-1 if q==1 else 1)
  out.append((q,str(l),str(h),w,v,D,E))
 return out
def bounds(rs):
 C=[(q,float(F(l)),float(F(h)),D) for q,l,h,w,v,D,E in rs]+[(q,float(1-F(h)),float(1-F(l)),E) for q,l,h,w,v,D,E in rs]
 W=max(D+E for q,l,h,w,v,D,E in rs);E=max(max(D,E) for q,l,h,w,v,D,E in rs)
 B3=max(max(D,E) for q,l,h,w,v,D,E in rs if q>=3)+max(D+E for q,l,h,w,v,D,E in rs if q>=3)
 def minv(d,z): return min(d*d*(s-D*s*s) for q,l,h,D in C for s in (3+l,3+h+z))
 return W,E,B3,minv(3,1/3),minv(8,.4),minv(5,.4),minv(12,3/7)
if __name__=='__main__':
 for N in (8,16,32):
  for T in range(4170,4226,2):
   r=rows(T/1000,N);b=bounds(r)
   print(N,T,*['%.8f'%a for a in b],flush=True)
   if b[3]>b[2] and b[4]>b[2]:
    json.dump([x[:5] for x in r],open('optimized-'+str(N)+'-'+str(T)+'.json','w'),separators=(',',':'))
    break
