"""Independent finite all-position cap for fixed exceptional cores.
Only exact fractions and raw invariant ternary tail interval.
"""
from fractions import Fraction as Q
from functools import cache
from math import isqrt
from argparse import ArgumentParser
I=Q(1,4),Q(4,5)
S='123'
BULKS={}
@cache
def F(w,t):
 for d in w[::-1]:t=1/(int(d)+t)
 return t
@cache
def H(w):return tuple(sorted(F(w,x) for x in I))
def cap(bans,A,B,verbose=False,threshold=None):
 assert all(v[::-1] in bans for v in bans)
 P={v[:k] for v in bans for k in range(len(v))}
 def ctx(s):return max((v for v in P if s.endswith(v)),key=len)
 def next_(s,d):
  return None if any((s+d).endswith(v) for v in bans) else ctx(s+d)
 def legal(s,u):
  for d in u:
   s=next_(s,d)
   if s is None:return False
  return True
 @cache
 def greedy(s,n,up=True):
  w=''
  for j in range(n):
   order=S if up==(j%2==0) else S[::-1]
   d=next(d for d in order if next_(s,d) is not None)
   w+=d;s=next_(s,d)
  return w
 def upper(w,s,n=34):return H(w+greedy(s,n,len(w)%2==0))[1]
 G=Q(isqrt(20*10**60),10**30)
 nb=Q(2)+2*I[1]
 anyout=upper('',ctx('3'))
 radius=max(map(len,bans))+3
 # Compute a simultaneous max over both allowed radius windows.
 # The two independent one-arm greedy bounds prune, but a spanning
 # forbidden word may disqualify their simultaneous pair.
 best=[Q(0),'','']; pairs_seen=0
 @cache
 def ab(w):return upper(w,ctx('3'+w),radius-len(w))
 def walk_bulk(l,r):
  nonlocal pairs_seen
  pairs_seen+=1
  u=3+ab(l)+ab(r)
  if u<=best[0]:return
  if min(len(l),len(r))==radius:
   best[:]=u,l,r
   return
  nexts=[(l+d,r) if len(l)<=len(r) else (l,r+d) for d in S]
  nexts=[(l,r) for l,r in nexts if not any(v in l[::-1]+'3'+r for v in bans)]
  for p,q in sorted(nexts,key=lambda pq:ab(pq[0])+ab(pq[1]),reverse=True):walk_bulk(p,q)
 cache_key=tuple(sorted(bans))
 if cache_key not in BULKS:
  walk_bulk('','')
  BULKS[cache_key]=best[:],pairs_seen
 (bulk,bl,br),pairs_seen=BULKS[cache_key]
 assert bulk<G
 W=A[::-1]+'3'+B; cap0=max(nb,bulk); exam=[]
 # Fixed sites; both uncertain tails carry their own terminal state.
 for k,d in enumerate(W):
  if d!='3' or k==len(A):continue
  a,b=W[:k][::-1],W[k+1:]
  up=3+upper(a,ctx(A))+upper(b,ctx(B))
  cap0=max(cap0,up);exam.append(('fixed',k,up))
 # Close outside neighbors. Enumerate only inward words not excluded
 # using the away direction's uniform cap and raw cylinder bounds.
 # Prove exclusion against a little above bulk (and not against G).
 cut=bulk if threshold is None else max(bulk,threshold)
 nodes=0
 for L,R in ((A,B),(B,A)):
  W=L[::-1]+'3'+R
  def walk(z,s):
   nonlocal cap0,nodes
   nodes+=1
   if 3+anyout+H(z)[1]<=cut:return
   U=z[::-1]+'3'
   if legal(ctx(L),U):
    v=3+upper(z+W,ctx(R))+upper('',ctx(L+U))
    cap0=max(cap0,v);exam.append(('outside',L,z,v))
   if len(z)>=radius-1:return
   for d in S:
    h=next_(s,d)
    if h is not None:walk(z+d,h)
  walk('',ctx('3'))
 # Simplify published cap without rounding inward.
 cap0=max(cap0,cut)
 if verbose:
  print('bulk',float(bulk),'cut',float(cut),'radius',radius,'extremal',bl,br,'bulk nodes',pairs_seen,'examined nodes',nodes)
  print('strongest direct clauses',sorted(exam,key=lambda t:t[-1],reverse=True)[:6])
 return cap0
if __name__=='__main__':
 a=ArgumentParser();a.add_argument('bans');a.add_argument('a');a.add_argument('b');v=a.parse_args()
 t=cap(v.bans.split(','),v.a,v.b,True)
 z=(t*10**15).__ceil__()
 print('all-position upper bound:',z,'/ 10^15','decimal',z/10**15)
 assert Q(z,10**15)**2<20
