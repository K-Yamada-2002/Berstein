from fractions import Fraction as Q
from math import floor,ceil
from pathlib import Path
import json,sys
s=sys.argv[1];a=json.load(open(s+'.json')); lines=Path(s+'.dat').read_text().splitlines();h=lines[0].split()
width=int(h[4])-int(h[3])+1
pitch=Q(a['pitch']);D=2**48
p=lambda i:f"{floor(pitch**i*D)} {ceil(pitch**i*D)}"
start=1+int(h[5])+int(h[6])
assert lines[start:start+width+1]==[p(i)for i in range(int(h[3]),int(h[4])+2)]
Path(s+'.dat.ratio-grid').write_text(str(width)+'\n'+'\n'.join(p(i)for i in range(-width,width+1))+'\n')
