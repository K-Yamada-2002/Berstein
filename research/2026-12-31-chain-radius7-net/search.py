"""Search independently certified point witnesses in the last nested gap."""
from math import isqrt
from functools import lru_cache
from fractions import Fraction as F
import json,sys,time
Q=1<<192
R=isqrt(3*Q*Q); B=( (R-Q)//2,R+1-Q )
R=isqrt(2*Q*Q); T=R-Q,R+1-Q
A=F('4.126042578828871934175946987579')
Z=F('4.126042578828871934175946993742')
U,V='221213212121','122123312111'
@lru_cache(maxsize=200000)
def matrix(w):
 if not w:return 1,0,0,1
 a,b,c,d=matrix(w[:-1]);t=int(w[-1]);return b,a+t*b,d,c+t*d
def hull(w,tail):
 a,b,c,d=matrix(w)
 vals=[(Q*(a*t+b*Q),c*t+d*Q) for t in tail]
 return min(x//y for x,y in vals),max(-(-x//y) for x,y in vals)
@lru_cache(maxsize=200000)
def bi(w):return hull(w,B)
@lru_cache(maxsize=200000)
def tw(w):return hull(w,T)
def scan(l,h):
 lo,hi=(l-3)*Q,(h-3)*Q
 a=lo.numerator//lo.denominator; b=-(-hi.numerator//hi.denominator)
 stack=[(U,V)]; nodes=0
 while stack:
  u,v=stack.pop();nodes+=1
  x,y=bi(u);z,w=bi(v)
  if y+w<=lo or x+z>=hi:continue
  p,q=tw(u);r,s=tw(v)
  if p+r>lo and q+s<hi:return dict(left=u,right=v,nodes=nodes)
  if nodes>=2000000 or max(len(u),len(v))>=95:raise RuntimeError((u,v,nodes))
  if y-x>=w-z:choices=[(u+d,v) for d in '12']
  else:choices=[(u,v+d) for d in '12']
  # Visit closest padded middle first
  choices.sort(key=lambda uv: abs(sum(tw(uv[0]))+sum(tw(uv[1]))-a-b),reverse=True)
  stack.extend(choices)
 raise RuntimeError('closed')
if __name__=='__main__':
 N=int(sys.argv[1])
 for i in range(N):
  a=A+(Z-A)*i/N;b=A+(Z-A)*(i+1)/N
  out=scan(a,b);out['i']=i;print(json.dumps(out),flush=True)
