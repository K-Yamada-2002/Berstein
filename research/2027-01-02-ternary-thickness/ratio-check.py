from fractions import Fraction as F
from itertools import combinations
import json
a,b=F(1,4),F(1)
for _ in range(3):a,b=1/(3+b),1/(1+a)
assert (a,b)==(F(5,19),F(19,24))
C=sorted((1/(d+b),1/(d+a),d)for d in (1,2,3))
assert all(a<=x<y<=b for x,y,d in C)
def A(x,r):return (x-a)*(1+r*b)/((b-a)*(1+r*x))
out=[]
for (l,h,d),(c,e,k) in combinations(C,2):
 assert l<h<c<e
 L=(h-l)/(c-h)*(1+c)/(1+l)
 direct=(A(h,1)-A(l,1))/(A(c,1)-A(h,1))
 assert L==direct
 out.append((d,k,L))
assert [v for d,k,v in out]==[F(21931,24725),F(16147,77165),F(16147,19565)]
m=max(v for _,_,v in out);assert m<F(887,1000)<1
print(json.dumps(dict(hull=[str(a),str(b)],pairs=[[d,k,str(v)]for d,k,v in out],max_upper=str(m),strict_upper='887/1000'),indent=2))
