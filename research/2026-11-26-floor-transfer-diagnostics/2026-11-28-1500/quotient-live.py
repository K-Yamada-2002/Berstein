"""Quotient a checked V1 live DFA by equal future word languages and keep physical shape memory."""
from collections import defaultdict
from hashlib import sha256
from itertools import product
from pathlib import Path
import json,sys
src,dst=sys.argv[1:3]
meta=json.loads(Path(src+".json").read_text())
live=sorted(meta["live_contexts"]); B=meta["forbidden"]; E=meta["ext"]
P={b[:k] for b in B for k in range(len(b))}
assert set(live)<=P
def update(s,d):
    w=s+d
    if any(b in w for b in B):return None
    q=max((p for p in P if w.endswith(p)),key=len)
    return q if q in live else None
def canon(a):
    first={}
    return {s:first.setdefault(a[s],s) for s in sorted(a)}
value={s:0 for s in live}
while True:
    h={s:tuple(value.get(update(s,d),-1) for d in '123') for s in live}
    if canon(value)==canon(h):break
    ix={}
    value={s:ix.setdefault(h[s],len(ix)) for s in live}
C=canon(value)
# Independent bisimulation check after finding the partition.
for s,t in product(live,repeat=2):
    if C[s]==C[t]:
        assert [C.get(update(s,d)) for d in '123']==[C.get(update(t,d)) for d in '123']

old=[tuple(k) for k in meta["geometry"]]
keys=[(C[s],k,e) for s,k,e in old]
new=sorted(set(keys)); rename=[new.index(k) for k in keys]
slots=[[i for i,p in enumerate(rename) if p==j] for j in range(len(new))]
X=iter(Path(src+".dat").read_text().splitlines())
header=next(X).split()
_,n,e,L,H,t,p,r=header
n,e,L,H,t,p,r=map(int,(n,e,L,H,t,p,r))
assert (n,e,r)==(len(old),len(E),0)
preamble=[next(X) for _ in range(t+p+H-L+2)]
sides=[]
for _ in old:
    w=tuple(map(int,next(X).split()))
    parity,lo,hi,anchor,tails=map(int,next(X).split())
    raw=[next(X) for _ in range(tails)]
    rows=[tuple(map(int,next(X).split())) for _ in E]
    sides.append((w,parity,lo,hi,anchor,raw,rows))
assert next(X,None) is None
lines=[]
def write(*s):lines.append(" ".join(map(str,s)))
for xs in slots:
    group=[sides[i] for i in xs]
    w,parity,lo,hi,anchor,raw,rows=group[0]
    assert all((s[1],s[4],s[5])==(parity,anchor,raw) for s in group)
    write(min(s[0][0] for s in group),max(s[0][1] for s in group))
    write(parity,min(s[2] for s in group),max(s[3] for s in group),anchor,len(raw))
    lines+=raw
    for rj, row in enumerate(rows):
        rivals=[s[-1][rj] for s in group]
        if row==(-1,):
            assert all(x==row for x in rivals)
            write(-1);continue
        st,sp,tag,l,h,*rest=row
        assert all(x[0]>=0 and (rename[x[0]],x[1:3],x[5:])==(rename[st],(sp,tag),tuple(rest)) for x in rivals)
        write(rename[st],sp,tag,min(x[3] for x in rivals),max(x[4] for x in rivals),*rest)
header[1]=str(len(new))
out="\n".join([" ".join(header),*preamble,*lines])+"\n"
Path(dst+".dat").write_text(out)
meta.update(geometry=new,prototypes=[meta["prototypes"][i[0]] for i in slots],
            original_geometry=old,context_canon=C,source_state_groups=slots)
for row in meta["root"]:
    if row:
        a,b=divmod(row["geom"],n)
        row["geom"]=len(new)*rename[a]+rename[b]
Path(dst+".json").write_text(json.dumps(meta,indent=2)+"\n")
print("suffix contexts",len(live),"to",len(set(C.values())), "side states",n,"to",len(new))
print(sha256(out.encode()).hexdigest())
