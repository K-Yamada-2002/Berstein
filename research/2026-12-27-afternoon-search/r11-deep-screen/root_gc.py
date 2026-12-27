"""Root-reachable conditional blocks using exact atom masks; does not prove closure."""
from pathlib import Path
from collections import defaultdict,deque
import struct,json,sys
src,dst=sys.argv[1:];_,raw=src,dst
x=Path(src).read_bytes();H=struct.Struct('<10I');head=list(H.unpack_from(x));n=head[-1];root,ra=head[-3:-1];p=40;B=[];owner=defaultdict(list);P=defaultdict(int)
def mask(a,b):return ((1<<(b-a))-1)<<a
for i in range(n):
 p0=p;r,nt,nd=struct.unpack_from('<3I',x,p);p+=12;tar=0
 for _ in range(nt):
  a,b=struct.unpack_from('<2I',x,p);p+=8;tar|=mask(a,b)
 assert tar and not P[r]&tar;P[r]|=tar;ds=defaultdict(int)
 for _ in range(nd):
  j,a,b=struct.unpack_from('<3I',x,p);p+=12;ds[j]|=mask(a,b)
 owner[r].append(i);B.append((r,tar,ds,x[p0:p]))
assert p==len(x);W=defaultdict(int);todo=deque();keep=set()
def add(r,v):
 if v&~W[r]:W[r]|=v;todo.append(r)
add(root,mask(ra,ra+1))
while todo:
 r=todo.popleft()
 for i in owner[r]:
  if i not in keep and W[r]&B[i][1]:
   keep.add(i);_,t,ds,_=B[i];add(r,t)
   for j,v in ds.items():add(j,v)
head[-1]=len(keep);Path(dst).write_bytes(H.pack(*head)+b''.join(B[i][-1]for i in sorted(keep)))
print(json.dumps(dict(original=n,retained=len(keep),root_proved=bool(P[root]&mask(ra,ra+1)),wanted=sum(v.bit_count()for v in W.values()),missing=sum((v&~P[r]).bit_count()for r,v in W.items()))))
