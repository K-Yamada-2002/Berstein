from fractions import Fraction as F
from pathlib import Path
import json,sys
q=Path(sys.argv[1]);a,b=map(F,sys.argv[2:4])
S=sorted(([F(l),F(r),*z] for l,r,*z in json.loads((q/'grafts.json').read_text())),key=lambda z:z[1],reverse=True)
M=(q/'mask.bin').read_bytes()
D=bytearray(len(M));Q=[];x=b
while x>a:
 v=min((z for z in S if z[0]<x<=z[1]),default=None)
 if v is None:break
 lo,hi,*r=v;c=max(a,lo)
 Q.append([str(c),str(min(hi,b)),*r])
 s,i,t=r[-3:]
 assert all(M[i:i+t-s+1])
 D[i:i+t-s+1]=b'\1'*(t-s+1)
 x=c
print(json.dumps(dict(entries=len(S),used=len(Q),wanted=float(a),upper=float(b),reached=float(x),demand=D.count(1),done=x==a)),flush=True)
if x==a:
 (q/'entry.json').write_text(json.dumps(dict(guard_floor=str(a),upper=str(b),chain=Q),indent=2)+'\n')
 (q/'demand.bin').write_bytes(D)
