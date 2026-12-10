"""Allow a jump over intermediate atlas cells on one arm only."""
import json,sys
from pathlib import Path
a,b=sys.argv[1:3]
m=json.loads(Path(a+'.json').read_text());p=Path(a+'.dat').read_text().splitlines()
h=p[0].split();T,P=map(int,h[5:7])
old={tuple(map(int,z.split())) for z in p[1+T:1+T+P]}
X=m['ext'];assert not X[0]
add=sorted({v for i,w in enumerate(X) if 5<=len(w)<=8 for v in [(i,0,0),(0,i,0)]}-old)
h[6]=str(P+len(add));p[0]=' '.join(h)
p[1+T+P:1+T+P]=[' '.join(map(str,x)) for x in add]
Path(b+'.dat').write_text('\n'.join(p)+'\n')
m['long_unilateral']=len(add);Path(b+'.json').write_text(json.dumps(m,indent=2)+'\n')
print(len(add))
