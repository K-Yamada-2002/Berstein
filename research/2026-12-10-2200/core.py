"""Exact gap endpoints: finite necessary prefixes, extremal tails, and L seams."""
from itertools import product
from functools import cache, lru_cache
from fractions import Fraction as Q
from math import lcm
import json

D='123'
J=(Q(5,19),Q(19,24))
@lru_cache(maxsize=120000)
def box(w):
 a,b=J
 for d in w[::-1]:a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
assert all(J[0]<=box(d)[0]<box(d)[1]<=J[1]for d in D)
assert box('3')[1]<box('2')[0]<box('2')[1]<box('1')[0]
@lru_cache(maxsize=120000)
def height(a,b,d=3):
 x,y=box(a);u,v=box(b)
 return d+x+u,d+y+v
DIR=tuple(product(D,repeat=2))

S=10**34
SS=S*S
@lru_cache(maxsize=160000)
def iBox(w):
 a,b=5*S//19,-(-19*S//24)
 for d in reversed(w):
  u=int(d)*S
  a,b=SS//(u+b),-(-SS//(u+a))
 return a,b
def roots(lo,hi,depth=44,cap=120):
 lo=lo.numerator*S//lo.denominator
 hi=-(-hi.numerator*S//hi.denominator)
 live=[('','')];counts=[]
 for k in range(1,depth+1):
  nxt=[]
  for p,q in live:
   for x,y in DIR:
    a,b=p+x,q+y
    x0,y0=iBox(a);z0,w0=iBox(b)
    top=min(hi,3*S+y0+w0)
    if max(lo,3*S+x0+z0)>top:continue
    w=a[::-1]+'3'+b
    if any(3*S+iBox(w[:j][::-1])[0]+iBox(w[j+1:])[0]>top for j,d in enumerate(w)if d=='3' and j!=len(a)):continue
    nxt.append((a,b))
    if len(nxt)>cap:return nxt,counts+[-len(nxt)]
  live=nxt;counts.append(len(live))
  if not live:break
 return live,counts

def necessary_bans(upper):
 open_=set([('','')]);out=set()
 for d in range(7):
  children={(a+x,b+y)for a,b in open_ for x,y in DIR}
  open_=set()
  for a,b in children:
   lo,hi=height(a,b)
   if lo>upper:out.add(a[::-1]+'3'+b)
   elif hi>upper:open_.add((a,b))
 # A shorter included forbidden block suffices to exclude its supersets.
 B=frozenset(w for w in out if not any(w[i:j] in out for i in range(len(w))for j in range(i+1,len(w)+1)if j-i<len(w)))
 assert B==frozenset(w[::-1]for w in B)
 return B

def automaton(B):
 keys=sorted({''}|{p[:i]for p in B for i in range(len(p))},key=lambda w:(-len(w),w))
 @cache
 def good(w):return not any(x in w for x in B)
 @cache
 def ctx(w):return next(k for k in keys if w.endswith(k))
 live={k for k in keys if good(k)}
 while True:
  nxt={k for k in live if any(good(k+d) and ctx(k+d) in live for d in D)}
  if nxt==live:break
  live=nxt
 @cache
 def extreme(ctx0,maximize):
  used={};w=''
  while (ctx0,maximize) not in used:
   used[ctx0,maximize]=len(w)
   d=next(d for d in (D if maximize else D[::-1])if good(ctx0+d)and ctx(ctx0+d)in live)
   w+=d;ctx0=ctx(ctx0+d);maximize=not maximize
  j=used[ctx0,maximize]
  return w[:j],w[j:]
 return good,ctx,live,extreme

def expanded(arm,n):
 p,t=arm;assert t
 return (p+t*(n//len(t)+1))[:n]
def equal(a,b):
 n=max(len(a[0]),len(b[0]))+lcm(len(a[1]),len(b[1]))
 return expanded(a,n)==expanded(b,n)
def equiv(A,B):
 return (equal(A[0],B[0])and equal(A[1],B[1])) or (equal(A[0],B[1])and equal(A[1],B[0]))
def endpoint_hull(arms):
 return height(expanded(arms[0],100),expanded(arms[1],100))

def compute_window(w,j,N):
 assert N<=j and j+N<len(w)
 return height(w[j-N:j][::-1],w[j+1:j+N+1],int(w[j]))

def prove_realization(arms,mlo):
 R=36
 # Each eventual period has window representatives here after its finite head
 # and after at least R further positions. More distant windows are identical.
 inner=max(len(p)+len(t)for p,t in arms)+R
 a,b=[expanded(arm,inner+R+1)for arm in arms]
 w=a[::-1]+'3'+b;center=len(a)
 assert Q(18,5)<mlo
 max_other=max(compute_window(w,j,R)[1] for j in range(center-inner,center+inner+1)if j!=center)
 assert max_other<mlo
 seams=[]
 # A cut at p+n*t+t[:phase], followed outward by 2 forever, has these
 # same 2R+1 windows for every sufficiently large n.
 for p,t in arms:
  permitted=[]
  for phase in range(len(t)):
   core=p+t*(2*R+2)+t[:phase]
   cut=len(core);z=core+'2'*(2*R+1)
   cap=max(compute_window(z,j,R)[1]for j in range(cut-R,cut+R))
   if cap<mlo:permitted.append((phase,cap))
  assert permitted,(p,t)
  phase,cap=min(permitted,key=lambda a:a[1]);seams.append([phase,str(cap)])
 print(json.dumps(dict(radius=R,checked_noncentral_positions=2*inner,noncentral_upper=str(max_other),verified_seams=seams)))

