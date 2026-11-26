"""Add only balanced 3+2 and 2+3 moves; keep every side row bit-identical."""
from pathlib import Path
from itertools import product
import json,sys
stem,out=sys.argv[1:]
a=Path(stem+'.dat').read_text().splitlines()
m=json.loads(Path(stem+'.json').read_text());E=m['ext']
h=a[0].split();n=int(h[5]);P=int(h[6]);assert n==m['grid']
start=n+1
known={tuple(map(int,row.split())) for row in a[start:start+P]}
extra=[(i,j,0) for i,j in product(range(len(E)),repeat=2) if sorted((len(E[i]),len(E[j])))==[2,3] and (i,j,0) not in known]
assert extra and all((j,i,0) in extra for i,j,_ in extra)
h[6]=str(len(known)+len(extra));a[0]=' '.join(h)
a[start+P:start+P]=[' '.join(map(str,s)) for s in extra]
Path(out+'.dat').write_text('\n'.join(a)+'\n')
m['selective_extra']=[(E[i],E[j]) for i,j,_ in extra]
Path(out+'.json').write_text(json.dumps(m,indent=2)+'\n')
print('added',len(extra),'pairs; no side rows changed')
