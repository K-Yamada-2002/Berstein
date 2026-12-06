"""Search short reversible guards by hitting exact violating continued fractions."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from time import monotonic
from collections import deque
import json,sys,os
J=(F(1,4),F(4,5)); A='123'
B0=tuple('1313 21312 311131213 312131113 3131 131212131'.split())
ROOTS=[('11133','12132'),('11133','12133')]
good_arms=('111331231323','121322112313')
if os.getenv("MIDDLE"):
 ROOTS=[('1111','1112')]
 good_arms=('11113','111213')
if os.getenv("RAW_BASE"):
 B0=()
@lru_cache(500000)
def box(w):
 a,b=J
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b

@lru_cache(None)
def Bstats(B):
 pr={w[:i]for w in B for i in range(len(w))}|{''}
 st=lambda s:max((p for p in pr if s.endswith(p)),key=len)
 que=[''];edges={}
 for s in que:
  edges[s]=tuple((d,st(s+d)) for d in A if not any((s+d).endswith(b)for b in B))
  if not edges[s]:return None
  for _,q in edges[s]:
   if q not in que:que.append(q)
 z={'':1}
 for _ in range(22):
  q={}
  for s,n in z.items():
   for d,t in edges[s]:q[t]=q.get(t,0)+n
  z=q
 return st,edges,sum(z.values())

def orbit(w):return tuple(sorted({w,w[::-1]}))
def normalize(B):
 C=set(B)
 return tuple(sorted(w for w in C if not any(v!=w and v in w for v in C)))

@lru_cache(None)
def guard(B,cut):
 a=Bstats(B)
 if a is None:return dict(status='dead context')
 st,edges,_=a
 maxlen=max(map(len,B),default=1)
 def legal(w):return not any(b in w for b in B)
 @lru_cache(10000)
 def opt(w):
  s=st(w); zz={}
  while (s,len(w)%2)not in zz:
   p=(s,len(w)%2);zz[p]=len(w)
   d,s=edges[s][0 if len(w)%2==0 else -1];w+=d
  q=zz[s,len(w)%2];a,b=w[:q],w[q:]
  return a,b,box(a+b*(56//len(b)+1))
 Q=[('','')];visits=0;lower=0
 while Q:
  p,q=Q.pop();visits+=1
  if visits>12000:return dict(status='unknown',visits=visits)
  x,y=opt(p),opt(q)
  U=3+x[2][1]+y[2][1]
  if U<=cut:lower=max(lower,U);continue
  V=3+x[2][0]+y[2][0]
  left=x[0]+x[1]*(max(maxlen+7,28)//len(x[1])+4)
  right=y[0]+y[1]*(max(maxlen+7,28)//len(y[1])+4)
  if V>cut and legal(left[:maxlen][::-1]+'3'+right[:maxlen]):
   w=left[::-1]+'3'+right
   assert legal(w)
   return dict(status='violated',visits=visits,arms=[x[:2],y[:2]],upper=float(U),lower=float(V),factors=w)
  if len(p)+len(q)>72:return dict(status='unknown',visits=visits)
  if box(p)[1]-box(p)[0]>=box(q)[1]-box(q)[0]:
   Q.extend((p+d,q)for d,_ in edges[st(p)] if legal((p+d)[::-1]+'3'+q))
  else:Q.extend((p,q+d)for d,_ in edges[st(q)] if legal(p[::-1]+'3'+q+d))
 return dict(status='safe',visits=visits,cap_fraction=str(lower),cap=float(lower))

def candidate_words(w,B,m):
 # The finite witness text includes at least one whole period and enough
 # margin on each side to expose every factor of length at most m.
 C={orbit(w[i:i+k]) for k in range(2,m+1)for i in range(len(w)-k+1)}
 return sorted(z for z in C if z and not any(b in a for a in z for b in B) and
        all(not any(b in a for b in z) for a in [u for p in ROOTS for u in p]+[u+'2'*m for u in good_arms]))

def screen(cut,m,pairs_limit):
 # Base and each candidate are monotone sublanguages. Prefixes and one exact
 # reference spectral point intentionally remain usable in this experiment.
 root=guard(B0,cut); assert root['status']=='violated'
 C=candidate_words(root['factors'],B0,m)
 seen=set();stats={};out=[];viol=[]
 for e in C:
  b=normalize(B0+e)
  if b in seen:continue
  seen.add(b);g=guard(b,cut);s=Bstats(b)
  stats[g['status']]=stats.get(g['status'],0)+1
  if g['status']=='safe':out.append((e,b,g,s[2],len(s[1])))
  if g['status']=='violated':viol.append((e,b,g,s[2]))
 out.sort(key=lambda r:(-r[3],len(r[0]),r[0]))
 enriched=[]
 for e,b,g,_ in sorted(viol,key=lambda r:-r[3])[:pairs_limit]:
  for z in candidate_words(g['factors'],b,m):
   c=normalize(b+z)
   if c in seen:continue
   seen.add(c);j=guard(c,cut);s=Bstats(c)
   if j['status']=='safe':enriched.append((e+z,c,j,s[2],len(s[1])))
 enriched.sort(key=lambda r:(-r[3],len(r[0]),r[0]))
 return dict(cut=str(cut),base_violation={k:v for k,v in root.items()if k!='factors'},tested_single=len(C),statuses=stats,
             tested_total=len(seen),safe_single=len(out),safe_paired=len(enriched),
             leading_single=out[:24],leading_double=enriched[:16],baseline_length22=Bstats(B0)[2])

if __name__=='__main__':
 t=monotonic()
 R=screen(F(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]));R['seconds']=monotonic()-t
 print(json.dumps(R,indent=2))
