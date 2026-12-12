"""Floating shortlist only; validate caps, marked guards and physical bands separately."""
from itertools import product,combinations
from functools import lru_cache
import json, math
A='123'
def W(k):return [''.join(x)for x in product(A,repeat=k)]
def orbit(w):return tuple(sorted({w,w[::-1]}))
def family(k):return sorted({orbit(w)for w in W(k) if '3' in w and '131' not in w})
def test(words,roots=('11/11','113/111','133/232','132/232','133/231')):
 B=set(words)
 r=max(len(b)for b in B)-1
 Q={b[:i] for b in B for i in range(len(b))}
 def q(w):return max((p for p in Q if w.endswith(p)),key=len)
 def valid(w):return not any(b in w for b in B)
 E={s:{a:q(s+a) for a in A if valid(s+a)} for s in Q}
 while any(not e for e in E.values()):
  live={s for s,e in E.items() if e}
  E={s:{a:t for a,t in E[s].items()if t in live} for s in live}
 if '' not in E:return None
 def mob(w,x):
  for a in w[::-1]:x=1/(int(a)+x)
  return x
 @lru_cache(None)
 def ext(s,k): # first k=0 digit minimises digit when maximising returned tail
  v=[] 
  for i in range(30):
   a=min(E[s]) if (i+k)%2==0 else max(E[s])
   v.append(a);s=E[s][a]
  return mob(''.join(v),0.5)
 def arc(w):
  s=q(w);a,b=(mob(w,ext(s,k)) for k in range(2))
  return min(a,b),max(a,b)
 arms=sorted(((arc(w)[1],w)for w in W(r) if valid(w) and q(w) in E),reverse=True)
 cap=3.60; witness=None
 for a,l in arms:
  if 3+a+arms[0][0]<=cap:break
  for b,u in arms:
   y=3+a+b
   if y<=cap:break
   if valid(l[::-1]+'3'+u):cap=y;witness=[l,u];break
 if cap>=4.202495:return None
 n={s:0 for s in E};n['']=1
 for _ in range(48):
  m=dict.fromkeys(E,0)
  for s,e in E.items():
   for t in e.values():m[t]+=n[s]
  n=m
 P=[]
 for root in roots:
  l,u=root.split('/')
  if valid(l) and valid(u) and q(l) in E and q(u) in E:
   a,b=arc(l);c,d=arc(u)
   if 3+a+c <= 4.202495 and 3+b+d >=4.202505:P.append(root)
 return dict(bans=sorted(B),cap=cap,cap_shift=witness,words48=sum(n.values()),roots=P)
F3=[o for o in family(3) if '131' not in o];F4=family(4)
base={('131',),('131','323'),('131','313')}
cases=set(base)
for o in F3+F4:cases.add(tuple(sorted({'131',*o})))
for a,b in combinations(F3,2):cases.add(tuple(sorted({'131',*a,*b})))
for a in [('323',),('313',),('333',),('233','332')]:
 for b in F4:cases.add(tuple(sorted({'131',*a,*b})))
for a,b in combinations(F4,2):cases.add(tuple(sorted({'131',*a,*b})))
for c in sorted(cases):
 x=test(c)
 if x:print(json.dumps(x))
print(json.dumps(dict(cases=len(cases),orbits3=len(F3),orbits4=len(F4))))
