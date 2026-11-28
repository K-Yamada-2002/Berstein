"""Keep previously checked physical bands whose complete atom run still exists."""
from pathlib import Path
from fractions import Fraction as Q
import json,sys
mask=Path(sys.argv[1]).read_bytes();out=set()
for p in sys.argv[3:]:
 a=json.load(open(p)); a=a['chain'] if isinstance(a,dict) else a
 for row in a:
  l,h,p,q,g,k,t,i,j=row
  assert 0<=i<=i+j-t<len(mask)
  if mask.find(b'\0',i,i+j-t+1)<0:out.add(tuple(row))
c=[]
for l,h in sorted((Q(x[0]),Q(x[1]))for x in out):
 if c and l<=c[-1][1]:c[-1][1]=max(h,c[-1][1])
 else:c.append([l,h])
gaps=sorted([(x-y,y,x)for (_,y),(x,_) in zip(c,c[1:])],reverse=True)
print(json.dumps({"records":len(out),"components":len(c),"range":[str(c[0][0]),str(c[-1][1])]if c else None,
 "ranked_gaps":[[float(l),float(h)]for d,l,h in gaps[:35]]}))
if sys.argv[2]!='-':Path(sys.argv[2]).write_text(json.dumps(sorted(out),separators=(',',':'))+'\n')
