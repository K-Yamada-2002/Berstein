"""Add integer-denominator-balanced non-spine moves without changing side geometry."""
from pathlib import Path
from itertools import product
from fractions import Fraction
import sys,json
src,dst=sys.argv[1:3]; cut=Fraction(sys.argv[3]) if len(sys.argv)>3 else Fraction(3,2)
m=json.loads(Path(src+".json").read_text());ext=m["ext"]
p=Path(src+".dat").read_text().splitlines();h=p[0].split();T=int(h[5]);P=int(h[6])
old={tuple(map(int,z.split())) for z in p[1+T:1+T+P]}
def q(w):
    a,b=0,1
    for z in map(int,w):a,b=b,a+z*b
    return b
allow={i:q(w) for i,w in enumerate(ext) if 2<=len(w)<=4}
add=[]
for i,j in product(allow,repeat=2):
    a,b=sorted((allow[i],allow[j]))
    if b>a*cut or len(ext[i])+len(ext[j])>7 or (i,j,0) in old:continue
    add.append((i,j,0))
assert { (j,i,x) for i,j,x in add }==set(add)
h[6]=str(P+len(add));p[0]=' '.join(h)
p[1+T+P:1+T+P]=[" ".join(map(str,j)) for j in add]
Path(dst+".dat").write_text("\n".join(p)+"\n")
m["balance"]={"source":src,"ratio":str(cut),"added":len(add)}
Path(dst+".json").write_text(json.dumps(m,indent=2)+"\n")
print("added",len(add),"balanced pairs")
