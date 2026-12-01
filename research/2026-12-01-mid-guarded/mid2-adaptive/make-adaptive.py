from fractions import Fraction as F
from pathlib import Path
from bisect import bisect_right
import json,sys
L,H=map(F,sys.argv[1:3]);a=sys.argv[3]
Z=2**48
lo,hi=int(L*Z),int(H*Z)
assert F(lo,Z)==L and F(hi,Z)==H
dat=Path('../mid2/candidate.dat').read_text().splitlines()
hdr=dat[0].split(); N,old=map(int,(hdr[1],hdr[5]));assert old==32
v=[i*Z//old for i in range(old+1)]
w=sorted(set(v+[lo,hi]));ng=len(w)-1;assert ng<=64;hdr[5]=str(ng)
B=Path('../mid2/held-93lost.bin').read_bytes()
I=[bisect_right(v,x)-1 for x in w[:-1]]
Q=bytearray(len(B)//old*ng)
for r,k in enumerate(I):Q[r::ng]=B[k::old]
Path(a+'.dat').write_text('\n'.join([' '.join(hdr)]+[f'{a} {b}' for a,b in zip(w,w[1:])]+dat[1+old:])+'\n')
Path(a+'.bin').write_bytes(Q)
S=json.load(open('../mid2/candidate.json'))
S['grid_adaptive']=[str(F(x,Z))for x in w];S['grid']=ng
Path(a+'.json').write_text(json.dumps(S,indent=2)+'\n')
t=w.index(lo);assert w[t+1]==hi;d=bytearray(len(Q));d[(168*211+4+105)*ng+t]=1;Path(a+'-parents.bin').write_bytes(d)
print(ng,t,L,H)
