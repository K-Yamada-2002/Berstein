from pathlib import Path
from itertools import product
from fractions import Fraction as F
import sys,json
src,dst,ratio,total=sys.argv[1:];ratio=F(ratio);total=int(total)
r=Path(src+'.dat').read_text().splitlines();m=json.loads(Path(src+'.json').read_text())
h=r[0].split();T,P=map(int,h[5:7]);E=m['ext']
rows=set(tuple(map(int,z.split())) for z in r[1+T:1+T+P]); assert len(rows)==P
def q(x):
 a,b=0,1
 for n in x:a,b=b,a+int(n)*b
 return b
kept={i:q(w) for i,w in enumerate(E) if 1<=len(w)<=5}
add=sorted((i,j,0) for i,j in product(kept,repeat=2) if len(E[i])+len(E[j])<=total and max(kept[i],kept[j])<=ratio*min(kept[i],kept[j]) and (i,j,0) not in rows)
h[6]=str(P+len(add));r[0]=' '.join(h);r[1+T:1+T]=[' '.join(map(str,x)) for x in add]
Path(dst+'.dat').write_text('\n'.join(r)+'\n');m['menu_ablation']={'balance':str(ratio),'sum_length':total,'added':len(add)}
Path(dst+'.json').write_text(json.dumps(m,indent=2))
print(dst,len(add))
