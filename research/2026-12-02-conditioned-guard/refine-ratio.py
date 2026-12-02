"""Matched exact bin subdivisions; duplicate old mask content, do not infer closure."""
from pathlib import Path
from fractions import Fraction as F
from math import floor,ceil
import argparse,json,re,numpy as np
P=argparse.ArgumentParser(description=__doc__)
P.add_argument('data');P.add_argument('mask');P.add_argument('failure_log');P.add_argument('output')
P.add_argument('--split',type=int,default=4)
o=P.parse_args()
raw=Path(o.data).read_text().splitlines();h=raw[0].split()
n,e,l,r,T,k=map(int,h[1:7]); span=r-l+1; pos=1+T+k; U=1<<48
rows=[]
for s in Path(o.failure_log).read_text().splitlines():
 m=re.search(r'geometry=(\d+) bin=(-?\d+) types=([\d,]+)(?:,| vertices=)',s)
 if m:
  g,b,t=m.groups()
  rows.extend((int(g),int(b),int(j))for j in t.split(',')if j)
assert rows
split={b for _,b,_ in rows}
live=np.fromfile(o.mask,dtype=np.uint8).reshape(n,n,span,T)
prefix=raw[1:pos];cuts=[];copies=[];idx={}
q=F(51,50)
for b in range(l,r+1):
 x,y=q**b,q**(b+1); a,c=floor(U*x),ceil(U*x)
 assert raw[pos+b-l]==f'{a} {c}'
 idx[b]=[]
 F0=o.split if b in split else 1
 for i in range(F0):
  z=U*(x+(y-x)*i/F0)
  a,c=floor(z),ceil(z)
  idx[b].append(len(copies)+l);copies.append(b-l);cuts.append(f'{a} {c}')
cuts.append(raw[pos+span])
h[4]=str(l+len(copies)-1)
Path(o.output+'.dat').write_text('\n'.join([' '.join(h)]+prefix+cuts+raw[pos+span+1:])+'\n')
live[:,:,copies].tofile(o.output+'.bin')
d=np.zeros((n*n,len(copies),T),dtype='u1')
for g,b,t in rows:
 assert live[g//n,g%n,b-l,t]
 for c in idx[b]:d[g,c-l,t]=1
d.tofile(o.output+'.sample.bin')
Path(o.output+'.json').write_text(json.dumps(dict(old_bins=span,new_bins=len(copies),parent_groups=rows,placements={str(b):idx[b] for b in sorted(split)}),indent=2)+'\n')
print(len(rows),len(copies),int(d.sum()))
