"""Diagnostic control: tighten only the comparison r boxes at marked sides."""
from pathlib import Path
import sys
a,z,*idx=sys.argv[1:];idx=set(map(int,idx))
p=Path(a).read_text().splitlines()
_,S,E,L,H,T,P,_=p[0].split()
S,E,L,H,T,P=map(int,(S,E,L,H,T,P))
i=1+T+P+(H-L+2)
for n in range(S):
    i+=1
    v=p[i].split();assert len(v)==5
    if n in idx:
        l,h=map(int,v[1:3])
        x=str((l+h)//2)
        v[1]=v[2]=x;p[i]=' '.join(v)
    M=int(v[-1])
    i+=1+M+E
assert i==len(p)
Path(z).write_text('\n'.join(p)+'\n')
