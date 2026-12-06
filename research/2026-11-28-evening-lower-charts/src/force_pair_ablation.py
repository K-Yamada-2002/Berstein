"""Try grammar-motivated macro moves crossing a forced next 3 (discovery)."""
from pathlib import Path
from itertools import product
import json,sys
x,y=sys.argv[1:]
m=json.load(open(x+'.json'));ext=m['ext']
s=Path(x+'.dat').read_text().splitlines();h=s[0].split()
t,p=map(int,h[5:7]);old={tuple(map(int,l.split()))for l in s[1+t:1+t+p]}
bans=m['forbidden']
short={i for i,w in enumerate(ext) if 0<len(w)<=2 and w[0]=='3' and not any(b in w for b in bans)}
long={i for i,w in enumerate(ext) if 3<=len(w)<=4 and not any(b in w for b in bans)}
new=sorted({u for a,b in product(short,long) for u in ((a,b,0),(b,a,0))}-old)
h[6]=str(p+len(new));s[0]=' '.join(h)
s[1+t+p:1+t+p]=[' '.join(map(str,u)) for u in new]
Path(y+'.dat').write_text('\n'.join(s)+'\n')
print(len(new))
