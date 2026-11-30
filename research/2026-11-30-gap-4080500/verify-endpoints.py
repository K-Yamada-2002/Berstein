"""Exact gap endpoints: finite necessary prefixes, extremal tails, and L seams."""
from itertools import product
from functools import cache
from fractions import Fraction as Q
from math import lcm
import json

D='123'
J=(Q(5,19),Q(19,24))
RATIONAL_GAP=Q('4.080500022282568910'),Q('4.080500049817431590')
LEFT=(Q('4.08050002228256889'),RATIONAL_GAP[0])
RIGHT=(RATIONAL_GAP[1],Q('4.080500049817431610'))
ARMS=(
 (('12113311322311132311132','311132'),('21321331331333133313331','3331')),
 (('12113311321132311132311','132311'),('21321331333133313331333','1333')),
)
assert RIGHT[1]<Q(22,5)
@cache
def box(w):
 a,b=J
 for d in w[::-1]:a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
assert all(J[0]<=box(d)[0]<box(d)[1]<=J[1]for d in D)
assert box('3')[1]<box('2')[0]<box('2')[1]<box('1')[0]
@cache
def height(a,b,d=3):
 x,y=box(a);u,v=box(b)
 return d+x+u,d+y+v
DIR=tuple(product(D,repeat=2))

def roots(lo,hi):
 live=[('','')];counts=[]
 for k in range(1,24):
  nxt=[]
  for p,q in live:
   for x,y in DIR:
    a,b=p+x,q+y;x0,y0=height(a,b);top=min(hi,y0)
    if max(lo,x0)>top:continue
    w=a[::-1]+'3'+b
    if any(height(w[:j][::-1],w[j+1:])[0]>top for j,d in enumerate(w)if d=='3' and j!=len(a)):continue
    nxt.append((a,b))
  live=nxt;counts.append(len(live))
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
SHORT_ARMS=(
 (('1211331132','231113'),('21321331','3313')),
 (('1211331132','113231'),('21321','3313')),
)
assert all(equiv(a,b) for a,b in zip(ARMS,SHORT_ARMS,strict=True))
def endpoint_hull(arms):
 return height(expanded(arms[0],100),expanded(arms[1],100))

def prove_extremality(arms,lo,hi,ismax):
 R,counts=roots(lo,hi); B=necessary_bans(hi);good,ctx,live,extreme=automaton(B)
 assert len(B)==133
 box_=endpoint_hull(arms);assert lo<box_[0]<box_[1]<hi
 good_count=equal_count=0
 for p,q in R:
  if not good(p[::-1]+'3'+q) or ctx(p)not in live or ctx(q)not in live:continue
  def extend(w):
   a,b=extreme(ctx(w),ismax^(len(w)%2==1))
   return w+a,b
  a,b=extend(p),extend(q)
  good_count+=1
  if equiv(arms,(a,b)):equal_count+=1;continue
  hh=endpoint_hull((a,b))
  assert (hh[1]<box_[0] if ismax else box_[1]<hh[0]),(p,q,a,b)
 assert equal_count>=1
 print(json.dumps(dict(side='left'if ismax else 'right',outer_counts=counts,
      necessary_bans=len(B),rooted_extremal_pairs=good_count,identical_endpoint_pairs=equal_count,
      canonical_arms=arms,proved_bounds=[str(x)for x in box_])))
 return box_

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

a=prove_extremality(ARMS[0],*LEFT,True)
b=prove_extremality(ARMS[1],*RIGHT,False)
assert a[1]<RATIONAL_GAP[0]<RATIONAL_GAP[1]<b[0]
prove_realization(ARMS[0],a[0]);prove_realization(ARMS[1],b[0])
print('Exact endpoint extremality and all-position guards passed. Run verify.py for the closed interval between the collars.')
