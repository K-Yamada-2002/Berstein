from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
import sys
J=Q(1,4),Q(4,5)
def hull(w):
    a,b=J
    for d in reversed(w):
        a,b=1/(int(d)+b),1/(int(d)+a)
    return a,b
p,q=hull("13"),hull("231")
assert p==(Q(13,17),Q(19,24)) and q==(Q(32,73),Q(19,43))
assert 3+2*p[0]>Q("4.52173")
assert 3+p[1]+q[1]<Q("4.25")
assert 3+2*q[1]<Q("4.25")
assert 3+Q(4,9)+Q(4,5)<Q("4.25")
count=0;cases=0
W=["".join(x) for x in product("123",repeat=4) if "131" not in "".join(x)]
for V in W:
    if V.startswith(("13","231")):continue
    if V[0]=="1":
        Vb=str(int(V[1])+1)+V[2:]
    else:
        Vb="1"+str(int(V[0])-1)+V[1:]
    assert "131" not in Vb and set(Vb)<=set("123")
    count+=1
    for U in W:
        P=U+"22"+Vb[::-1];T=U+"22"+V[::-1]
        sset="23" if max(U[0],Vb[0])>="2" else "12"
        for s,w in product(sset,repeat=2):
            word="22"+P+s+T+"3"+P+w+"22"
            mark=len("22"+P+s+T)
            for j,d in enumerate(word):
                if d=="3" and j!=mark:
                    assert word[j-1] in "23" or word[j+1] in "23"
            cases+=1
HERE=Path(__file__).resolve().parent
repo=HERE.parents[2]
MESH=repo/"research/2026-12-28-mesh"
sys.path.insert(0,str(MESH))
import geometry
menu=geometry.entries("one")
assert len(menu)==79 and menu[1]=="11/12"
receipt=json.loads((repo/"research/2026-12-28-frontier-fine/receipt.json").read_text())
entries=receipt["entries"]
assert len(entries)==len(menu) and sum(entries)==entries[1]==497413
assert all(x==0 for i,x in enumerate(entries) if i!=1)
print(json.dumps(dict(orientation_count=count,seam_pairs=cases,entry=menu[1],
    successful_advances=entries[1]),indent=2))
