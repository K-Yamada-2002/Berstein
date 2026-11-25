"""Find cap paths from a periodic phase of either arm of each rooted endpoint."""
import importlib.util,json
from pathlib import Path
spec=importlib.util.spec_from_file_location('C','cap-projection.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
T=m.reachable();J=json.load(open('alternate-gap.json'))
C={}
for s in ['left_endpoint','right_endpoint']:
 rows=[]
 for u,k in J[s]:
  w=k*32
  for d in range(len(k)):
   p=w[d:d+14][::-1]
   if p not in T:continue
   z=''
   while T[p] is not None:
    p=T[p];z+=p[0]
   rows.append([d,z])
   break
  else:raise ValueError('no cap path in this periodic phase')
 C[s]=rows
print(C)
Path('alternate-gap-caps.json').write_text(json.dumps(C,indent=2)+'\n')
