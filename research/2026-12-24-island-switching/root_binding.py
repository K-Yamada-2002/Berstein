"""Regenerate the exact physical root band (conditional on closure)."""
import sys,json,hashlib
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
sys.path.insert(0,str(Path(sys.argv[1])/"research/2026-12-20-width"))
from chart import Chart
from verify import Binding
bans=tuple(json.loads(Path(sys.argv[2]).read_text())["bans"])
W,D,T=100,192,64
c=Chart(bans,W,D,'2.42',memory=1,group='23+12')
c.write(Path('candidate.chart'),T)
N=c.n;row=380480;u,v='1132233','1222213'
rows=[f'0 {D}']*(2*N*N*W)
b=Binding(c, rows)
full=list(b.bands(u,v));assert len(full)==1 and full[0][2]['cell']==row
b.rows[row]='124 125'
lo,hi,info=next(b.bands(u,v))
Q=10**40;s=isqrt(2*Q*Q)
xlo=F(4412332508*Q-75568*(s+1),1033091887*Q)
xhi=F(4412332508*Q-75568*s,1033091887*Q)
assert lo<xlo<=xhi<hi
print(json.dumps(dict(pair=[u,v],states=N,W=W,D=D,T=T,row=row,point_atom=[124],candidate=[info]),indent=2))
