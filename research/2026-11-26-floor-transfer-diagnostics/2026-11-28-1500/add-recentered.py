"""Add a catalogue of moderately asymmetric short moves (discovery trial)."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json,sys
src,dst=sys.argv[1:3]
p=Path(src+".dat").read_text().splitlines()
m=json.loads(Path(src+".json").read_text()); ew=m["ext"]
h=p[0].split(); T,P=map(int,h[5:7])
def q(w):
    a,b=0,1
    for x in map(int,w): a,b=b,a+x*b
    return b
previous=[tuple(map(int,row.split())) for row in p[1+T:1+T+P]]
old=set(previous); missing=[]
for i,j in product(range(len(ew)),repeat=2):
    n,k=sorted((len(ew[i]),len(ew[j])))
    if not (1<=n<=3 and k==4 and (i,j,0) not in old):continue
    a,b=sorted((q(ew[i]),q(ew[j])))
    if 3*b<=5*a or 5*b>11*a:continue
    missing.append((i,j,0))
assert {(b,a,c) for a,b,c in missing}==set(missing)
h[6]=str(P+len(missing));p[0]=' '.join(h)
p[1+T+P:1+T+P]=[" ".join(map(str,j)) for j in missing]
Path(dst+".dat").write_text("\n".join(p)+"\n")
m["recenter_trial"]={"source":src,"base_pairs":P,"added":len(missing),
  "max_length":4,"ratio":["5/3","11/5"],"condition":"relative image closer to zero at both ends"}
Path(dst+".json").write_text(json.dumps(m,indent=2)+"\n")
print("new pair count",len(missing),dict(Counter(tuple(sorted((len(ew[i]),len(ew[j])))) for i,j,_ in missing)))
