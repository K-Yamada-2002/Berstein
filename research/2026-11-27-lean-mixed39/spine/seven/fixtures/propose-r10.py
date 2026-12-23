from pathlib import Path
from fractions import Fraction as F
from functools import cache
import math,json
B=['313','1213121'];RV=B;R=10
floor=F('4.44537')
data=json.loads(Path('original-chain.json').read_text())
roots=[(a,b,l,r) for a,b,l,r,*_ in data['chain']]
@cache
def bx(w):
 a,b=F(1,4),F(4,5)
 for d in reversed(w): a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
@cache
def legal(w):return not any(x in w for x in B)
@cache
def build(cap,a,b):
 fixed={-i:d for i,d in enumerate(a,1)}|{i:d for i,d in enumerate(b,1)}|{0:'3'}
 def propose(l,r,k):
  w=l[::-1]+'3'+r
  if k is None:
   if not legal(w): return '.'
  else:
   i=k-len(l); j=-i
   if any(fixed.get(i+n,w[n])!=w[n] for n in range(len(w))): return '.'
   if j<0 and not legal(w) or j>=len(w) and not legal(w): return '.'
   if 0<=j<len(w) and (not legal(w[:j]) or not legal(w[j+1:])): return '.'
  x,y=bx(l);u,v=bx(r)
  if 3+y+v<=cap:return '.'
  if 3+x+u>cap or len(l)==len(r)==R:raise ValueError((l,r,k,cap))
  left=len(r)==R or len(l)<R and y-x>=v-u
  return ('L' if left else 'R')+''.join(propose(l+x,r,k) if left else propose(l,r+x,k) for x in '123')
 try:
  return dict(bulk=propose('','',None),
         near={k:propose('','',k) for k in sorted((k for k in range(-R,R+1) if k),key=lambda k:(abs(k),k))})
 except ValueError:
  return None
profiles={};assignment={}; count=0
for i,(lo,hi,l,r) in enumerate(roots):
 L=max(F(lo),floor)
 options={floor}
 for d in (10**2,10**3,10**4,10**5,10**6,10**7,10**8):
  options.add(max(floor,F(math.floor(L*d),d)))
 for cap in sorted(options):
  if build(cap,l,r) is None:continue
  cand=sorted([(s+t,s,t) for s in range(len(l)+1) for t in range(len(r)+1)])
  for _,x,y in cand:
   test=build(cap,l[:x],r[:y])
   if test is not None:
    key=f'{cap}:{l[:x]}/{r[:y]}'
    profiles[key]=dict(cap=str(cap),root=l[:x]+'/'+r[:y],radius=R,bans=B,**test)
    assignment[i]=key
    break
  else: raise RuntimeError('unreachable')
  break
 else:
  print('not covered',i,l,r,str(L),flush=True);continue
 count+=1
print(f'{count} / {len(roots)} charts; {len(profiles)} profiles;',list(profiles),flush=True)
Path('guards.json').write_text(json.dumps(dict(count=count,profiles=profiles,assignment=assignment),indent=2)+'\n')
assert count==len(roots)
