from pathlib import Path
import sys
from collections import defaultdict
inp,del_path,out=map(Path,sys.argv[1:4])
removed=defaultdict(set)
for l in del_path.open():
 r,a=map(int,l.split());removed[r].add(a)
count=0;nd=0
with inp.open() as f,out.open('w') as g:
 for r,l in enumerate(f):
  if r not in removed:g.write(l);continue
  v=list(map(int,l.split()));a=[(i,j)for i,j in zip(v[::2],v[1::2])]
  d=removed.pop(r);s=[]
  for i,j in a:
   for k in sorted(x for x in d if i<=x<j):
    nd+=1
    if i<k:s.extend((i,k))
    i=k+1
   if i<j:s.extend((i,j))
  g.write(' '.join(map(str,s))+'\n')
assert not removed
print('removed',nd)
