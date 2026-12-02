"""Exact dyadic half-atoms for a one-step explanatory control."""
from pathlib import Path
import argparse,json,numpy as np
P=argparse.ArgumentParser(description=__doc__)
P.add_argument('data');P.add_argument('mask');P.add_argument('output');P.add_argument('sample',nargs='?')
o=P.parse_args()
a=Path(o.data).read_text().splitlines(); h=a[0].split()
n,e,l,u,t,p=map(int,h[1:7]); T=2*t;assert t==32
rows=[]
for i,s in enumerate(a[1:1+t]):
 x,y=map(int,s.split());assert (x,y)==(i*(1<<43),(i+1)*(1<<43))
 z=(x+y)//2;rows.extend((f'{x} {z}',f'{z} {y}'))
h[5]=str(T)
Path(o.output+'.dat').write_text('\n'.join([' '.join(h)]+rows+a[1+t:])+'\n')
def expand(f,o0):
 A=np.fromfile(f,dtype='u1');assert A.size==n*n*(u-l+1)*t and A.max()<=1
 B=np.repeat(A,2);B.tofile(o0)
 return int(A.sum()),int(B.sum())
print(expand(o.mask,o.output+'.bin'))
if o.sample:print(expand(o.sample,o.output+'.sample.bin'))
