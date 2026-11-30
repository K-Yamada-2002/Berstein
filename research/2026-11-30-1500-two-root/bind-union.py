"""Bind exact arithmetic candidates to a connected target and make row demand."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
maskpath,L,H,name,*files=sys.argv[1:]
L,H=F(L),F(H)
rows=[v for f in files for v in json.loads(Path(f).read_text())]
mask=Path(maskpath).read_bytes()
for R in rows:
    a,b,p,q,g,k,t,idx,end=R
    assert 0<=t<=end<32 and all(mask[z]==1 for z in range(idx,idx+end-t+1))
cur=H
out=[]
top=H
while cur>L:
    cands=[v for v in rows if F(v[0])<cur<=F(v[1])]
    if not cands:break
    v=min(cands,key=lambda v:(F(v[0]),v[8]-v[6],len(v[2])+len(v[3]),v[2],v[3]))
    lo=max(F(v[0]),L)
    out.append([str(lo),str(cur),*v[2:]])
    cur=lo
bound=bytearray(len(mask))
for _,_,_,_,_,_,t,idx,end in out:
    for i in range(idx,idx+end-t+1):bound[i]=1
yes=cur==L
print(json.dumps(dict(full=yes,pieces=len(out),right=str(top),left=str(cur),approx=float(cur),seeded=sum(bound))),flush=True)
if out:
    Path(name+'.chain.json').write_text(json.dumps(dict(guard_floor=str(cur),upper=str(top),chain=out,reaches=str(top)),indent=2)+'\n')
    Path(name+'.demand.bin').write_bytes(bound)
