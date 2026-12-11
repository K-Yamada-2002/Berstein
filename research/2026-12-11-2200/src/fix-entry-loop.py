"""Do not let the inner type index overwrite the left state across ratio bins."""
from pathlib import Path
import sys
src,out=map(Path,sys.argv[1:])
s=src.read_text()
a=['  i,u0,u1,r=u;j,z0,z1,s=z',' if a==b and i==j else ','   g=i*n+j']
b=['  left_state,u0,u1,r=u;right_state,z0,z1,s=z',' if a==b and left_state==right_state else ','   g=left_state*n+right_state']
for x,y in zip(a,b):assert s.count(x)==1;s=s.replace(x,y)
out.write_text(s)
