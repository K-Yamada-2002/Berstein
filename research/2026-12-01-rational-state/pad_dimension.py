"""Exact two-sided binary-tail insertion checks at strictly guarded points.

Dimension follows separately from Moreira's regular Cantor sum theorem.
"""
from fractions import Fraction as F
from pathlib import Path
import json,sys
from point_guard import run, check_center, hull
from audit_rational_lasso import witness
R=25
pad='2'*(2*R+2)
panel=hull(pad)
def phase(p,P,k,bound):
    get=lambda i:int(P[(k+i)%len(P)])if i<0 else 2
    join=max(check_center(get,i,R)[1] for i in range(-R,R+1))
    if join>=bound:return None
    old=hull((P[k:]+P[:k])*max(3,1+R//len(P)))
    sign=1 if panel[0]>old[1] else -1 if panel[1]<old[0] else 0
    if not sign:return None
    if (len(p)+k)%2:sign=-sign
    return (sign,k,join)
for l in Path(sys.argv[1]).read_text().splitlines():
    row=json.loads(l); t=F(row['height'])
    r=run(row,R)
    if not r or r['violations']or r['inconclusive']:continue
    armok=[{} for _ in range(2)]
    for i,(p,P) in enumerate(zip(row['prefixes'],row['periods'])):
        for k in range(len(P)):
            x=phase(p,P,k,t)
            if x and x[0] not in armok[i]:
                a,b,c=x
                armok[i][a]={'phase':b,'seam_bound':float(c),'certified_strict':c<t}
            if len(armok[i])==2:break
    print(json.dumps({'height':row['height'],'radius':R,'pad_length':len(pad),'arms':armok,
       'sectors':sorted(set(armok[0])&set(armok[1]))}))
