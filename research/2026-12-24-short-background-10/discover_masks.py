"""Witness-guided monotone search across local symmetric
intermediate subshifts S8 <= Y <= F4. Search need not visit every lattice node:
an unsafe explicit witness must lose at least one of its 8-blocks.
"""
import sys,json,itertools
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from heapq import heappop,heappush
from discovery_helpers import A,F4,words,legal
F6=F4|{'11131113','31113111'}
if len(sys.argv)!=4:
 raise SystemExit('usage discover_masks.py REPO LENGTH CAP')
W=Path(sys.argv[1]).resolve()/'research'/'2026-12-19-kf-obstructions'
sys.path.insert(0,str(W))
from language import Language
def digits(w):return tuple(map(int,w))
L=int(sys.argv[2]);cap=F(sys.argv[3])
orbits=sorted({min(w,w[::-1]) for w in words(L) if legal(w,F4) and not legal(w,F6)})
print('orbits',orbits,flush=True)
def bans(mask):return F4|{x for j,w in enumerate(orbits) if mask>>j&1 for x in (w,w[::-1])}
def solve(mask):
 B=bans(mask);g=Language((1,2,3),[digits(w)for w in B])
 m=max(map(len,B))-1
 @lru_cache(None)
 def ends(w):
  return g.endpoint_outer(digits(w),False,64)
 @lru_cache(None)
 def tail(w):
  q=g.extremal_tail(g.scan(digits(w)),len(w)%2==1)
  return w+''.join(map(str,q.prefix)), ''.join(map(str,q.period))
 todo=[(F(-5),'','')];visits=0;safeupper=F(4)
 while todo:
  z,l,r=heappop(todo);visits+=1
  if -z<=cap:
   safeupper=max(safeupper,-z)
   return {'safe':True,'upper':str(safeupper),'visits':visits}
  if len(l)==len(r)==m:
   a,b=ends(l);c,d=ends(r)
   if 3+a+c>cap:
    (s,p),(u,q)=tail(l),tail(r)
    ll=s+p*L;rr=u+q*L;seq=ll[::-1]+'3'+rr
    assert legal(seq,B)
    present={min(seq[i:i+L],seq[i:i+L][::-1]) for i in range(len(seq)-L+1)}
    hit=[j for j,w in enumerate(orbits) if w in present]
    assert hit and not any(mask>>j&1 for j in hit)
    return {'safe':False,'witness':[[s,p],[u,q]],'lower':str(3+a+c),'hit':hit,'visits':visits}
   raise ValueError('trunc interval overlaps cap',str(3+a+c),str(3+b+d))
  for d in A:
   x,y=(l+d,r) if len(l)<=len(r) else (l,r+d)
   if not legal(x[::-1]+'3'+y,B):continue
   X,Y=ends(x),ends(y)
   if X is not None and Y is not None:
    heappush(todo,(-3-X[1]-Y[1],x,y))
 return {'safe':True,'upper':str(safeupper),'visits':visits}
seen=set();valid=[];cert=[];pending=[0]
while pending:
 mask=heappop(pending)
 if mask in seen or any(mask&k==k for k in valid):continue
 seen.add(mask)
 result=solve(mask);cert.append({'mask':mask,**result})
 if result['safe']:
  valid=[k for k in valid if k&mask!=mask]
  valid.append(mask);print('safe',mask,[orbits[j]for j in range(len(orbits))if mask>>j&1],result,flush=True)
 else:
  pending.extend(mask|1<<j for j in result['hit'])
  # Masks grow through the bit subset lattice. Heap need not preserve order.
  import heapq
  heapq.heapify(pending)
print('done',len(seen),'safe-minimal',sorted(valid),flush=True)
Path(f'opt-{L}-{sys.argv[3]}.json').write_text(json.dumps({'length':L,'cap':str(cap),'orbits':orbits,'maximal_masks':sorted(valid),'certificate':cert},indent=2))
