"""Optional off-diagonal longer move pairs on otherwise unchanged V1 atlas."""
import json,sys
from pathlib import Path
from itertools import product
a,b=sys.argv[1:3];m=json.loads(Path(a+'.json').read_text())
ext=m['ext']
p=Path(a+'.dat').read_text().splitlines();h=p[0].split();T,P=map(int,h[5:7])
old={tuple(map(int,z.split())) for z in p[1+T:1+T+P]}
def den(w):
 x,y=0,1
 for z in w:x,y=y,x+int(z)*y
 return y
q=[den(w) for w in ext]
add=[]
for i,j in product(range(len(ext)),repeat=2):
 u,v=len(ext[i]),len(ext[j])
 if not (min(u,v)>=2 and 6<=u+v<=8 and u!=v):continue
 x,y=sorted((q[i],q[j]))
 if y<=2*x and (i,j,0) not in old:add.append((i,j,0))
h[6]=str(P+len(add));p[0]=' '.join(h)
p[1+T+P:1+T+P]=[' '.join(map(str,e)) for e in add]
Path(b+'.dat').write_text('\n'.join(p)+'\n')
m['mixed_menu']=len(add);Path(b+'.json').write_text(json.dumps(m,indent=2)+'\n')
print(len(add))
