"""Elementary positive dimension bound for genuine centered rational-height fibers."""
from verify import cf,image
from fractions import Fraction as Q
from pathlib import Path
import json
maxcost=(0,Q(0));count=0
for f in sorted(Path('.').glob('pairs-[0-9][0-9].txt')):
 for row in f.read_text().splitlines():
  q,k,u,v,a,b,c,d=row.split(); assert a[0]!=c[0]
  I,J=image(a),image(c);assert I[1]<J[0] or J[1]<I[0]
  x,y=cf(a),cf(c);cost=(x[2]+x[3])*(y[2]+y[3]);maxcost=max(maxcost,(cost,Q(q)));count+=1
assert count==2685 and maxcost[0]<2**119
print(json.dumps(dict(count=count,max_cost=str(maxcost[0]),height=str(maxcost[1]),strict_dimension_lower='1/119'),indent=2))
