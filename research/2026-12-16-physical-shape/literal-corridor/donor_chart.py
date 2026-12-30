from slice0 import denom
from corridor import *
from fractions import Fraction as F
import math
import argparse
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('graph')
 p.add_argument('root',nargs=2)
 p.add_argument('--band',nargs=2,default=V)
 o=p.parse_args();J=json.loads(Path(o.graph).read_text());n=len(J['geometry'])
 xs=list(map(lambda w:make(w,64),o.root))
 ratios=[denom(a) for a in xs]
 r=tuple((ratios[0][i]/ratios[1][1-i])**2 for i in (0,1))
 if r[0]>=1:
  xs.reverse();r=1/r[1],1/r[0]
 ids=[J['geometry'].index([a.state,len(a.word)%2,a.word[-2:]]) for a in xs]
 file=Path(o.graph).with_suffix('.dat')
 with file.open() as fd:
  magic,ns,e,lo,hi,K,npairs,root=fd.readline().split()
  assert magic=='FREIMAN_DYADIC_GRAPH_V1' and int(ns)==n
  for _ in range(int(K)+int(npairs)+int(hi)-int(lo)+2):next(fd)
  shape=[]
  for i in range(n):
   next(fd)
   par,left,right,anchor,count=map(int,next(fd).split())
   shape.append((par,F(left,2**48),F(right,2**48)))
   for _ in range(count+int(e)):next(fd)
 for i,a in zip(ids,xs):
  par,v,w=shape[i]; _,_,c,d=a.mat
  assert par==len(a.word)%2 and v<=F(c,d)<=w
 p=F(J['pitch']);rr=[float(x) for x in r]
 k=math.floor(math.log(rr[0],float(p)))
 assert p**k<r[0]<=r[1]<p**(k+1)
 q=next(s for s in range(16) if p**(16*k+s)<r[0]**16<=r[1]**16<p**(16*k+s+1))
 l,u,v,h=heights(*xs)
 a,b=map(lattice,o.band)
 assert u<a<b<v
 ks=[((64-i)*l+i*v,(64-i)*u+i*h) for i in range(65)]
 needed=[i for i in range(64) if ks[i][0]<=64*b and ks[i+1][1]>=64*a]
 enclosed=[i for i in range(64) if ks[i][1]<=64*a<64*b<=ks[i+1][0]]
 print(json.dumps(dict(geometry=ids[0]*n+ids[1],ids=ids,bin=k,slice=q,ratio=rr,
  atoms=needed,enclosed=enclosed,words=[a.word for a in xs])))
