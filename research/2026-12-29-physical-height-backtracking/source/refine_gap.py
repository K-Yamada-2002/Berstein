from fractions import Fraction as F
from math import lcm
import json,sys
report=json.load(open(sys.argv[1]));entry=report[str(int(sys.argv[2]))]
I=entry['fractions'];assert len(I)==2
a,b=F(I[0][1]),F(I[1][0]);pad=(b-a)/10;a-=pad;b+=pad
lo,hi=map(F,open(sys.argv[3]).read().split())
print(str(lo+(hi-lo)*a),str(lo+(hi-lo)*b),file=sys.stderr)
r=list(map(int,open(sys.argv[4]).read().split()));i,j,sg=r[:3];X,Y=r[3:7],r[7:11]
h=[F(x)+t*(y-x) for t in (a,b) for x,y in zip(X,Y)]
den=lcm(*(v.denominator for v in h))
print(' '.join(map(str,[i,j,sg,*[int(v*den) for v in h]])))
