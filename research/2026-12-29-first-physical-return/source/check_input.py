from fractions import Fraction as F
from pathlib import Path
import json,sys
c=json.load(open(sys.argv[1]));p,=json.load(open(sys.argv[2]))
v=Path(sys.argv[3]).read_text().split();i,j,s,*H=map(int,v[:7]);G,P,Q,Z=H
row=(((i*len(c['charts'])+j)*2+s)*(len(c['cuts'])-1))+p['row']%(len(c['cuts'])-1)
assert row==p['row'] and P>0 and Q>0
assert (F(Q,P+Q),F(G,P+Q),F(-Z,P+Q))==tuple(map(F,(p['Q'],p['G'],p['Z'])))
assert v[7:]==['13313','211113','6','8'];print('input exact')
