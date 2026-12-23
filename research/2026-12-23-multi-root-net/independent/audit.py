"""Independent rational endpoint and sweep audit; imports no repository modules."""
from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict
from math import isqrt
import json,sys
S=2**180; K=isqrt(2*S*S)
assert K*K<2*S*S<(K+1)**2
J=(F(K-S,S),F(K+1-S,S))
assert F(1,4)<J[0]<J[1]<F(4,5)
E=F(1,100000000); H=2**60
for d in (1,2,3):
 assert F(1,4)<=1/(d+F(4,5))<=1/(d+F(1,4))<=F(4,5)
def cf(word):
 lo,hi=J
 for d in reversed(word):
  assert d in '123';d=int(d)
  lo,hi=1/(d+hi),1/(d+lo)
 return lo,hi
def height(word,k):
 a,b=cf(word[:k][::-1]);c,d=cf(word[k+1:])
 return int(word[k])+a+c,int(word[k])+b+d
def swept(intervals,lo,hi):
 # independent event sweep on exact coordinates, clip to domain.
 ev=defaultdict(int); ev[lo]+=0;ev[hi]+=0
 for a,b in intervals:
  a,b=max(a,lo),min(b,hi)
  if a>=b:continue
  ev[a]+=1;ev[b]-=1
 uncovered=[];cur=0; xs=sorted(ev)
 for a,b in zip(xs,xs[1:]):
  cur+=ev[a]
  if cur==0:
   if uncovered and uncovered[-1][1]==a: uncovered[-1]=(uncovered[-1][0],b)
   else:uncovered.append((a,b))
  assert cur>=0
 assert cur+ev[xs[-1]]==0
 return uncovered
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
c=json.loads((root/'certificate.json').read_text())
assert list(map(F,c['scope']))==[F(41,10),F(41699999,10000000)]
lo=F((F(c['scope'][0])*H).__floor__(),H);hi=F((F(c['scope'][1])*H).__ceil__(),H)
assert F(c['eps'])==E
nets=[]
for p in c['entries']:
 e=json.loads((root/p).read_text())
 assert F(e['eps'])==E and F(e['guard'])<F(e['lo'])-E
 assert max(map(len,e['pair']))<=24 and set(e['bans'])=={w[::-1] for w in e['bans']}
 L=(F(e['lo'])*H).__floor__();U=(F(e['hi'])*H).__ceil__()
 assert F(e['guard'])+E<F(L,H) # avoid sub-tick boundary ambiguity
 # Independent reconstruction by toggling intervals at each supplied gap endpoint
 ends=[L,U]+[n for gap in e['gaps'] for n in gap]
 prev=L
 for a,b in e["gaps"]:
  assert prev<=a<b<=U;prev=b
 ends.sort()
 nets.extend((F(a,H),F(b,H)) for a,b in zip(ends[::2],ends[1::2]) if a<b)
gaps=swept(nets,lo,hi)
assert [(a*H,b*H) for a,b in gaps]==[tuple(gap) for gap in c['remaining']]
w=json.loads((root/'final-witnesses.json').read_text())
assert F(w['epsilon'])==E and w['gaps']==c['remaining']
witnesses=[]; margins=[]; other=0; dl=[]
for u,v in w['arms']:
 tape=u[::-1]+'3'+v;k=len(u)
 l,h=height(tape,k)
 assert l>F(18,5)
 assert l<=h and h-l<E*2
 dh=l-F(18,5)
 for j,d in enumerate(tape):
  if j==k or d!='3':continue
  low,high=height(tape,j)
  assert l>high,(u,v,j,l-high)
  dh=min(dh,l-high);other+=1
 margins.append(dh);dl.append(len(tape))
 witnesses.append((h-E,l+E))
assert len(witnesses)==3339
assert not swept(witnesses,*gaps[0]) and not swept(witnesses,*gaps[1])
assert not swept(nets+witnesses,lo,hi)
print('entries:',len(c['entries']))
print('net intervals:',len(nets))
print('uncovered net intervals:',[(int(a*H),int(b*H)) for a,b in gaps])
print('witnesses:',len(witnesses),'other digit 3 checks:',other)
print('min strict margin lower bound:',format(float(min(margins)),'.18g'))
print('tape length range:',min(dl),max(dl))
print('Exact rational sweep, including outward tick endpoints, PASS.')
