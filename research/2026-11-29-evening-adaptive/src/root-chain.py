import json,sys
from pathlib import Path
from fractions import Fraction as Q
p,f,j,L,H=sys.argv[1:]
r=json.loads(Path(p).read_text())
lo,hi=Q(L),Q(H)
r=[(Q(row[0]),Q(row[1]),row[2:]) for row in r]
chain=[]
x=lo
mask=bytearray(len(Path(f).read_bytes()))
while x<hi:
 b,a,d=max(((b,a,d) for a,b,d in r if a<=x<b),default=(x,x,[]))
 if b==x: break
 h=min(b,hi)
 chain.append([str(x),str(h),*d])
 _,_,g,k,t,off,last=d
 mask[off:off+last-t+1]=b'\1'*(last-t+1)
 x=h
Path(j+'.json').write_text(json.dumps(dict(guard_floor=str(lo),upper=str(hi),reaches=str(x),chain=chain),indent=2))
Path(j+'.parents.bin').write_bytes(mask)
print('goal',float(lo),float(hi),'reached',float(x),'links',len(chain),'geometries',sorted({z[4] for z in chain}))
