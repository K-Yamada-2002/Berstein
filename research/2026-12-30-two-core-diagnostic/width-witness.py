"""Concrete exact width-ratio compatibility in abstract chart boxes for 5-digit kernels.
This is not an adopted rank move or proof of physical reachable shape.
"""
from pathlib import Path
import sys,json
from fractions import Fraction as F
root=Path('../reserved/research').resolve();sys.path.insert(0,str(root/'2026-12-28-escape'))
from audit_landings import Chart,Q,U,N
C=Chart(Path('../rescache/state'));r=F(C.ratio[0],Q)
records=[]
for src,word in [(15,'13112'),(21,'31211')]:
    q=[]
    for i,row in enumerate(C.adj[:34]):
        for d,j in enumerate(row,1):
            if j==src:
                w=(d,)+tuple(map(int,word));end=C.follow(i,w)
                for k in C.ends(end):
                    x0,x1=C.diameter(i,k,w)
                    for v in range(N):
                        statewords=[(v,())]
                        for e0 in range(3):
                            for t,u in statewords:
                                for j2 in C.ends(t):
                                    y0,y1=C.diameter(v,j2,u)
                                    if F(x0,y1)>=r*r and F(x1,y0)<=1/(r*r):
                                        # The exact ratio itself need not be known: full rigorous outer range compatible.
                                        q.append(dict(start=i,word=''.join(map(str,w)),end=k,other_start=v,other_word=''.join(map(str,u)),other_end=j2,relative=[str(F(x0,y1)),str(F(x1,y0))]))
                            statewords=[(j,u+(d,)) for i,u in statewords for d,j in enumerate(C.adj[i],1) if j>=0]
    records.append(dict(source=src,core=word,examples=len(q),one=q[0] if q else None))
print(json.dumps(dict(minimum_width_ratio=str(r),records=records),indent=2))
