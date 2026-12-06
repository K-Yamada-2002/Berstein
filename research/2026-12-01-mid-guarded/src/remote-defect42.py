from fractions import Fraction as Q
from functools import cache
from itertools import product
from collections import Counter
import json,sys
B=sys.argv[1].split(',');cut=Q(sys.argv[2]);A='123';J=(Q(5,19),Q(19,24))
good=lambda s:all(w not in s for w in B)
@cache
def F(w):
 a,b=J
 for c in w[::-1]:a,b=1/(int(c)+b),1/(int(c)+a)
 return a,b
def near(p,q,R=3):
 c=0
 for x,y in ((p,q),(q,p)):
  for j in range(1,R+1):
   todo=[(x,y)]
   while todo:
    l,r=todo.pop();c+=1
    if len(r)<j:
     todo.extend((l,r+d)for d in A if good(r+d));continue
    if r[j-1]!='3':continue
    a,b=F(r[:j-1][::-1]+'3'+l);e,f=F(r[j:])
    if 3+b+f<=cut:continue
    if 3+a+e>cut:return False,c,(l,r,j,str(3+a+e))
    if len(l+r)>36:return None,c,(l,r,j)
    if b-a>=f-e:todo.extend((l+d,r)for d in A if good(l+d))
    else:todo.extend((l,r+d)for d in A if good(r+d))
 return True,c,None
lo,hi=Q('4.199999'),Q('4.200001')
rows=[];total=Counter()
todo=[('13','23')]
while todo:
 p,q=todo.pop();a,b=F(p);c,d=F(q)
 if 3+b+d<lo or 3+a+c>hi:continue
 assert good(p)and good(q)
 if max(len(p),len(q))>=6:
  v,n,w=near(p,q)
  total[str(v)]+=1
  if v:rows.append(dict(root=[p,q],guard_nodes=n,hull=[str(3+a+c),str(3+b+d)]))
  continue
 if b-a>=d-c:todo.extend((p+x,q)for x in A if good(p+x))
 else:todo.extend((p,q+x)for x in A if good(q+x))
print(json.dumps(dict(guard=cut.__str__(),candidates=total,passed=rows),indent=2))
