"""Exact dyadic independent audit of the constructive point net."""
from pathlib import Path
from fractions import Fraction as F
import json,sys

D=1<<130
C0=F(41421356237309504880168872420969807856,10**38)
C1=C0+F(1,10**38)
assert (1+C0)**2 < 2 < (1+C1)**2
def down(z):return z.numerator*D//z.denominator
def up(z):return -(-z.numerator*D//z.denominator)
C=(down(C0),up(C1))
S=D*D
def head(d,L):
 k=int(d)*D
 return S//(k+L[1]),-(-S//(k+L[0]))

def maximum(w):
 N=len(w);A=[C];B=[C]
 for x,y in zip(w,w[::-1]):
  A.append(head(x,A[-1]));B.append(head(y,B[-1]))
 L=[18*D//5];H=[-(-18*D//5)]
 for j,d in enumerate(w):
  if d!='3':continue
  L.append(3*D+A[j][0]+B[N-1-j][0]);H.append(3*D+A[j][1]+B[N-1-j][1])
 return max(L),max(H)

path,lo,hi,bins=sys.argv[1:]
a,b=map(F,(lo,hi)); scale=10**15; n=int(bins)
s=-(-(b-a)*scale//n); assert s.denominator==1
step=F(s,scale);m=-(-(b-a)//step)
rows={}
for l in Path(path).read_text().splitlines():
 j,w=l.split();j=int(j)
 assert 0<=j<m and j not in rows and '3'in w and set(w)<=set('123')
 l,r=map(lambda z:F(z,D), maximum(w))
 assert max(F(18,5),a+j*step)<l<=r<min(b,a+(j+1)*step),(j,w)
 rows[j]=(l,r)
box=[(a,a)]+[rows[i]for i in sorted(rows)]+[(b,b)]
gap=max(z[1]-v[0]for v,z in zip(box,box[1:]))
bound=-(-gap*10**18//1)
print(json.dumps(dict(netsize=len(rows),gridbins=m,scan=[lo,hi],
  largest_possible_disjoint_subinterval_upper=f'{bound//10**18}.{bound%10**18:018d}',
  endpoint_padding='all 2s; periodic approximation proves L membership')))
