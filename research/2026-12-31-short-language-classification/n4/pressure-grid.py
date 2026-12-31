# Reuse exact checker with parameter grid; independent fixed s values.
from pathlib import Path
import sys,json
s=Path('pressure-vector.py').read_text().split('X=json.load(open(sys.argv[1]))')[0]
exec(s)
V=json.load(open(sys.argv[1])); result=[]
for v in V:
 r=[check(v,F(t))for t in sys.argv[4:]];print(v['mask'],r,flush=True);result.append(dict(mask=v['mask'],receipts=r))
json.dump(dict(mesh=M,max_steps=B,scale=S,results=result),open(sys.argv[1].replace('maximal-','pressure-grid-'),'w'),indent=2)
