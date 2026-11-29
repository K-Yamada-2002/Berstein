from bisect import bisect_right
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import json,sys
B={'131','132','231'}
D='123'
def good(w):return w[-3:] not in B
def extend(w,n):
 for _ in range(n):w=[p+c for p in w for c in D if good(p+c)]
 return w
@cache
def extremal(s,parity):
 a=''
 for i in range(37):
  order=D if not parity else D[::-1]
  c=next(c for c in order if good(s+c))
  a+=c;s=(s+c)[-2:];parity=not parity
 return a
def bound(w):
 a,b=Q(0),Q(1)
 for c in w[::-1]:a,b=1/(int(c)+b),1/(int(c)+a)
 return a,b
def child(w):
 h=extremal(w[-2:],len(w)%2);l=extremal(w[-2:],1-len(w)%2)
 L=bound(w+l);H=bound(w+h)
 assert L[1]<H[0]
 return (L,H,w)
def calculate(lo,hi,n):
 A=sorted(child(w) for w in extend(['1221122'],n)); R=sorted(child(w) for w in extend(['221333'],n))
 assert all(R[x][1][0]<R[x+1][0][1] for x in range(len(R)-1))
 S=1<<100
 def fl(x):return x.numerator*S//x.denominator
 def ce(x):return -fl(-x)
 def ir(X):return [(ce(l[1]),fl(h[0]),fl(l[0]),ce(h[1]),w) for l,h,w in X]
 A,R=ir(A),ir(R)
 rs=[l for l,h,u,v,w in R];Z=3*S
 out=[];c=fl(lo);goal=ce(hi);maxw=0
 while c<goal:
  top=c;row=None;cs=c-Z
  for l,h,u,v,w in A:
   i=bisect_right(rs,cs-l)-1
   if i>=0:
    a,b,x,y,q=R[i];e=h+b+Z
    if e>top:top=e;row=(w,q,Z+u+x,Z+v+y)
  assert row is not None, (c/S,len(out))
  w,q,L,H=row
  maxw=max(maxw,H-L)
  out.append((w,q,str(Q(c,S)),str(Q(min(top,goal),S))))
  c=top
 assert Q(maxw,S)<Q('0.0000000064')
 maxw=Q(maxw,S)
 return len(A),len(R),float(maxw),out
if __name__=='__main__':
 a,b,x,rows=calculate(Q('4.1282225'),Q('4.128225'),int(sys.argv[2]) if len(sys.argv)>2 else 8)
 Path(sys.argv[1]).write_text(json.dumps(rows))
 print(a,b,len(rows),x)
