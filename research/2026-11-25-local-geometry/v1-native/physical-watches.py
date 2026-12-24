"""Write bit addresses for both orientations of the bound 4.1 root cells."""
import json,sys
from pathlib import Path
m=json.load(open(sys.argv[1]));S=len(m['geometry']);N=m['width'];T=m['grid'];watch=set()
for r in m['root']:
 if not r or not r['bins'] or r['lower'][0]>=4.100000002 or r['upper'][1]<=4.099999998:continue
 g=r['geom'];i,j=divmod(g,S)
 for h,bs in [(g,r['bins']),(j*S+i,[-1-b for b in r['bins']])]:
  for b in bs:watch.update(((h*(2*N+1)+b+N)*T+t) for t in range(T))
assert watch
Path(sys.argv[2]).write_text('\n'.join(map(str,sorted(watch)))+'\n')
