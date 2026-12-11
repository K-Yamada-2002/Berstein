"""Pick distinct, exact physical entries covering the full same window."""
from pathlib import Path
from fractions import Fraction as F
import json,sys
J,lo,hi,M,out,depth=sys.argv[1:];lo,hi=map(F,(lo,hi));D=Path(out);D.mkdir(parents=True,exist_ok=True);A=Path(M).read_bytes()
pick={};n=0
for x,y,a,b,g,k,j,i,h in json.load(open(J)):
    if F(x)>lo or F(y)<hi:continue
    assert 0<=i<=i+h-j<len(A) and all(A[i:i+h-j+1])
    n+=1
    score=(h-j,abs(k),len(a)+len(b),a,b)
    if g not in pick or score<pick[g][0]:pick[g]=(score,[str(lo),str(hi),a,b,g,k,j,i,h])
rows=sorted(pick.values(),key=lambda abst:abst[0])[:int(depth)]
for k,(_,row) in enumerate(rows):
    r=D/str(k);r.mkdir(exist_ok=True)
    (r/'entry.json').write_text(json.dumps(dict(guard_floor=str(lo),upper=str(hi),chain=[row]),indent=2)+'\n')
    _,_,_,_,g,bi,j,i,h=row
    b=bytearray(len(A));b[i:i+h-j+1]=b'\x01'*(h-j+1)
    (r/'entry.json.demand').write_bytes(b)
print(json.dumps(dict(entry_rows=n,distinct_geometries=len(pick),selected=len(rows))))
