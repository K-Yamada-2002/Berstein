"""Learn necessary words until the least outside tail is attainable."""
from fractions import Fraction as Q
from functools import cache
from math import isqrt
import json
A='1234';J=Q(1,5),Q(5,6);T=Q('4.498461955485')
def cf(w,t):
 for d in w[::-1]:t=1/(int(d)+t)
 return t
@cache
def H(w):return tuple(sorted(cf(w,t) for t in J))
def peak(a,b,c):
 l,h=H(a);u,v=H(b)
 return int(c)+l+u,int(c)+h+v
def greedy(bans,start):
 P={w[:i] for w in bans for i in range(len(w))}
 def ctx(w):return max((s for s in P if w.endswith(s)),key=len)
 edges={s:[(d,ctx(s+d)) for d in A if not any((s+d).endswith(w) for w in bans)] for s in P}
 live=set(P)
 while True:
  new={s for s in live if any(v in live for d,v in edges[s])}
  if new==live:break
  live=new
 s=ctx(start);w='3';used={}
 while (s,len(w)%2) not in used:
  used[s,len(w)%2]=len(w)
  choose=[(d,v) for d,v in edges[s] if v in live]
  d,s=choose[-1 if len(w)%2==0 else 0]
  w+=d
 i=used[s,len(w)%2]
 return w[:i],w[i:]
init=['14','41','24','42','31313']
lp,lq=greedy(init,'443')
lower=H(lp+lq*20)[0]
# Any mixed block of 4s of length >=3 has height > T. Infinite
# half-block uses the fixed point; shorter even power gives >= fixed point.
assert 4+lower+cf('444',lower)>T
assert 4+2*lower>T
bans=set(init+['444','343'])
cutoff=Q(1)
a,b=Q(0),Q(1)
for _ in range(60):
 x=(a+b)/2
 if 4+x+1/(4+x)>T:b=x
 else:a=x
cutoff=b
def force(bans):
 prev='3'
 states=['3']
 for _ in range(16):
  states=[w+d for w in states for d in A if H(w+d)[0]<cutoff
       and all(z not in prev[::-1]+'44'+w+d for z in bans)]
  if not states:raise ValueError("no possible prefix")
  from os.path import commonprefix
  prev=commonprefix(states)
  if len(states)>4000:break
 return prev
for it in range(75):
 forced=force(bans)
 print('forced',len(forced),forced,flush=True)
 p,b=greedy(bans,forced[::-1]+'443')
 N=max(120,len(p)+len(b)*7+36)
 R=(p+b*((N+len(b))//len(b)))[:N]
 W=R[::-1]+'44'+R;cent=N
 y=H(R);minH=[4+x+1/(4+x) for x in y]
 vals=[];cut=[]
 r=18
 # Every radius-18 window is either next to the core or wholly periodic.
 for k in range(r,len(W)-r):
  if k in (N,N+1) or W[k] not in '34':continue
  a,b0=peak(W[k-r:k][::-1],W[k+1:k+r+1],W[k])
  vals.append((b0,k))
  if a>T:
   for q in range(1,r+1):
    a,b0=peak(W[k-q:k][::-1],W[k+1:k+q+1],W[k])
    if a>T:cut.append((q,W[k-q:k+q+1]));break
 z=max(vals)[0]
 print(it,p,b,'center',float(minH[0]),'other upper',float(z),'cuts',sorted(set(cut))[:8],flush=True)
 if z<minH[0]:
  result=dict(prefix=p,period=b,cuts=sorted(bans),lower_num=(minH[0]*10**24).__floor__(),
     upper_num=(minH[1]*10**24).__ceil__(),max_other_numerator=(z*10**12).__ceil__())
  print(json.dumps(result));break
 if not cut:print('balance failed below cutoff',flush=True);break
 new={z for _,v in cut for z in (v,v[::-1])}-bans
 if not new: print('cross guard insufficient',flush=True);print(json.dumps(sorted(bans)));break
 bans.update(new)
