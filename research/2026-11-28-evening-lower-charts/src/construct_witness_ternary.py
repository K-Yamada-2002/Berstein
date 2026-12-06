"""Search explicit eventually-2 rooted words only. A separate guard proves membership."""
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
import sys,json
from lookup import cfmat
rows,bs,L,H=sys.argv[1:]
L,H=Q(L),Q(H)
bans=bs.split(',')
ok=lambda w:all(b not in w for b in bans)
Z=10**45;x=isqrt(2*Z*Z)
J=Q(x,Z)-1,Q(x+1,Z)-1
def extend(w):
 for pad in ('','1','3','11','2'):
  if ok(w+pad+'2'*20):return w+pad
 raise ValueError(w)
def frac(w):
 a,b,c,d=cfmat(w)
 return tuple(sorted((a*t+b)/(c*t+d)for t in J))
def expr(w):
 a,b,c,d=cfmat(w)
 N,M=b-a,a;E,F=d-c,c;D=E*E-2*F*F
 return Q(N*E-2*M*F,D),Q(M*E-N*F,D)
best=None
data=json.load(open(rows));data=data['chain']if isinstance(data,dict)else data
for p,q in sorted({(r[2],r[3])for r in data},key=lambda z:(len(z[0])+len(z[1]),z)):
 U,V=extend(p),extend(q)
 a,b=frac(U);c,d=frac(V)
 x,y=3+a+c,3+b+d
 if not L<x<=y<H:continue
 i,j=expr(U);k,l=expr(V)
 print(json.dumps(dict(root=[U,V],outer_roots=[p,q],bounds=[str(x),str(y)],display=float(x),exact=[str(3+i+k),str(j+l),2])))
 break
else:raise SystemExit("no explicit hit in specified pool")
