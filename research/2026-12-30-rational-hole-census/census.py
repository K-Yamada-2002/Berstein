"""Outward/inner integer enclosure of all rational holes and potential local peaks.
No floats used. At fixed Q, only tests a necessary local cover pattern."""
from math import gcd,isqrt
from fractions import Fraction
from bisect import bisect_right
from collections import Counter
from argparse import ArgumentParser
from time import monotonic
import json
S=1<<80
def ceil(a,b): return -(-a//b)
def radii(t,q):
 u,v=t.numerator,t.denominator
 # sqrt(t² ±4/q²), scaled floor
 A=isqrt(((u*u*q*q-4*v*v)*S*S)//(v*v*q*q))
 B=isqrt(((u*u*q*q+4*v*v)*S*S)//(v*v*q*q))
 lo=u*S//v; hi=ceil(u*S,v)
 # odd endpoints may need outward division by 2
 return ((B-lo+2)//2,(B-hi)//2,(hi-A+1)//2,(lo-A-1)//2)
def census(N,t,ratios=None):
 # Same scaled lifts over [-1,2], exact finite truncation.
 # Only representatives in [0,1) survive as canonical components.
 intervals=[]
 for q in range(1,N+1):
  bo,bi,ao,ai=radii(t,q)
  for p in range(q):
   if gcd(p,q)!=1: continue
   x=p*S//q; y=ceil(p*S,q)
   for sh in (-S,0,S):
    intervals.append((x-bo+sh,y-bi+sh,x+ai+sh,y+ao+sh,p+sh*q//S,q))
 intervals.sort()
 # lo/hi enclosures, min-den center. For ambiguous comparisons stop.
 comps=[]
 for l0,l1,r0,r1,p,q in intervals:
  if not comps:
   comps.append([l0,l1,r0,r1,p,q])
   continue
  L0,L1,R0,R1,P,Q=comps[-1]
  if l1<R0:
   if q==Q and p!=P: raise AssertionError('two representatives')
   if q<Q:P,Q=p,q
   comps[-1]=[min(L0,l0),min(L1,l1),max(R0,r0),max(R1,r1),P,Q]
  elif l0>=R1:
   comps.append([l0,l1,r0,r1,p,q])
  else: raise AssertionError(('ambiguous overlap',N,t,p,q))
 base=[x for x in comps if 0<=x[-2]<x[-1]]
 # prove repeated copies exactly enclose same endpoint signature.
 lookup={ (x[-2],x[-1]): x for x in comps }
 for c in base:
  if c[-2]==0: # p=0 component near the interior of [-1,2]
   assert c[3]-c[0]< S//2
  for k in (-1,1):
   p,q=c[-2:]; a=lookup.get((p+k*q,q))
   # edge-truncated copies may be incomplete, use full periodic repeats below.
   if a and a[0]>-S and a[3]<2*S:
    assert a==[*(v+k*S for v in c[:4]),p+k*q,q]
 full=sorted([*( [*(v+k*S for v in c[:4]),c[-2]+k*c[-1],c[-1]] for c in base for k in (-2,-1,0,1,2))])
 start_l=[x[0] for x in full]
 def find(l,h):
  i=bisect_right(start_l,l)-1
  c=full[i]
  if c[1]<l and h<c[2]: return c
  if h<c[0]: return None
  # Could touch a following component; check both exact enclosure.
  nxt=full[i+1]
  if h<nxt[0] and l>c[3]: return None
  raise AssertionError(('ambiguous endpoint',N,t,l,h,c,nxt))
 # reflection by frac(t) precisely enclosed
 shift=t%1; L=shift.numerator*S//shift.denominator; H=ceil(shift.numerator*S,shift.denominator)
 byword=Counter(); byQ=Counter(); minQ=None; stats=Counter(); examples=[]
 for X in base:
  l0,l1,r0,r1,p,q=X
  # endpoints of J=t-X
  A=find(L-r1,H-r0); B=find(L-l1,H-l0)
  if A is None or B is None: stats['one_endpoint_outside']+=1;continue
  if A==B:stats['one_component_contains_both']+=1;continue
  if max(A[-1],B[-1])>q:stats['not_denominator_peak']+=1;continue
  # endpoint coverage ensures A & B cross and neither contains J.
  stats['candidate_peak']+=1;minQ=q if minQ is None else min(minQ,q)
  if A[-1]>B[-1]:A,B=B,A
  a,b=A[-1],B[-1]; p1,p2=A[-2],B[-2]
  # To extract a canonical CF extension, both p/a and R/b can be
  # represented by lifts; compare exact convergent recurrences.
  def digits(p,q):
   out=[]
   while q:
    d,r=divmod(p,q);out.append(d);p,q=q,r
   return out
  seq=digits(p2,b); pn,p0,qn,q0=0,1,1,0
  match=None
  for j,k in enumerate(seq):
   pn,p0=p0,k*p0+pn;qn,q0=q0,k*q0+qn
   if (p0,q0)==(p1,a):match=j+1;break
  assert match is not None and match<len(seq),(p1,a,p2,b,q)
  w=''.join(map(str,seq[match:]))
  assert w.startswith('3') and not w.startswith(('33','321'))
  if t>=Fraction(17,4): assert not w.startswith('322')
  if w=='3':
   assert q<2*b
   if t>=Fraction(17,4): assert 8*q<15*b
  byword[w[:3]]+=1;byQ[str((q-1)//100*100+1)]+=1
  if len(examples)<10:examples.append([a,b,q,w,p1,p2,p])
 return {'N':N,'t':str(t),'components':len(base),'statistics':dict(stats),'minQ':minQ,'words':dict(byword),'byQ_100':dict(byQ),'examples':examples}
if __name__=='__main__':
 import sys
 N=int(sys.argv[1]);ts=[Fraction(x) for x in sys.argv[2:]]
 start=monotonic()
 for t in ts:
  print(json.dumps(census(N,t),sort_keys=True),flush=True)
 print('elapsed',monotonic()-start)
