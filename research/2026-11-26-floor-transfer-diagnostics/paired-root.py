"""Independent check of the actual q physical binding and matched return."""
from math import gcd
from fractions import Fraction as Q
from pathlib import Path
import sys,json
from guard import H
from roots import read
def calc(w):
 a,b,c,d=1,0,0,1
 for x in map(int,w[::-1]):a,b,c,d=c,d,a+x*c,b+x*d
 return a,b,c,d
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def inv(m):
 a,b,c,d=m
 return d,-b,-c,a
def conj(A,B):return mul(mul(A,B),inv(A))
def origin(M):
 a,b,c,d=M;g=gcd(c,d-a,b)*(-1 if c<0 else 1)
 return c//g,(d-a)//g,-b//g
A='121231212312112111111132113211';B='212331331211111112112221111111'
U='32113211';V='2221111111'
L,R=calc(U),calc(V)
assert L[0]+L[3]==R[0]+R[3]==398 and L[0]*L[3]-L[1]*L[2]==R[0]*R[3]-R[1]*R[2]==1
F=conj(calc(A),L);G=conj((-10,11,0,10),conj(calc(B),R))
assert all(f*G[0]==g*F[0] for f,g in zip(F,G))
X=H(A+U*15);Y=H(B+V*15)
p=origin(F);mid=Q(-p[1],2*p[0])
YY=Q('1.1')-Y[1],Q('1.1')-Y[0]
assert X[1]<mid and YY[1]<mid or X[0]>mid and YY[0]>mid
assert X[0]<=YY[1] and YY[0]<=X[1]
# No shorter balanced pure periodic return. CF digit uniqueness forces a
# repeat of each primitive period, and their positive eigenvalues are powers.
def primitive(w):return next(w[:i] for i in range(1,len(w)+1) if len(w)%i==0 and w[:i]*(len(w)//i)==w)
assert primitive(U)=='3211' and primitive(V)==V
E=calc(primitive(U));assert mul(E,E)==L and E[0]+E[3]==20
m,l,h,bands,ratios,rows=read(sys.argv[1]);g=m['root'][2]
i,j=divmod(g['geom'],len(rows))
assert (A,B)==(g['l'],g['r'])
assert set(map(tuple,m['anchor_overrides']))=={(i,'','3211'),(j,'',V)}
assert [U,V] in m['extra'] and all(m['geometry'][k]==m['geometry'][z] for k,z in ((i,i),(j,j)))
import bisect
def im(w,U):
 a,b,c,d=calc(w)
 return sorted((a*x+b)/(c*x+d) for x in U)
def physical(R,i,j,n):
 x=im(R[0],rows[i][1]);y=im(R[1],rows[j][1])
 z=im(R[0],rows[i][2]);t=im(R[1],rows[j][2])
 wl,wh=3+x[0]+y[0],3+x[1]+y[1]
 rl,rh=3+z[0]+t[0],3+z[1]+t[1]
 a=Q('4.1'); assert wh<a<rl, 'root missing'
 lows=[(n,o) for n,(c,d) in enumerate(bands) if (o:=(1-c)*wh+c*rh)<=a<=(1-d)*wl+d*rl]
 return float((a-wh)/(rh-wh)),[n for n,_ in lows]
t,ts=physical((A,B),i,j,0)
print('exact q physical pair phase',i,j,'bin',g['bins'],'q knot',t,'type list',ts)
if len(sys.argv)>2:
 mask=Path(sys.argv[2]).read_bytes()
 for r,mode in zip(m['root'][2:],('forward','reflected')):
  gg=r['geom'];k=r['bins'][0];b=(gg*(h-l+1)+(k-l))*len(bands)
  ii,jj=divmod(gg,len(rows));_,qq=physical((r['l'],r['r']),ii,jj,0)
  print(mode,'surviving q types',[(o,b+o) for o in qq if mask[b+o]])
