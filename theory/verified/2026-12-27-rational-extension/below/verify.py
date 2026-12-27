"""Independent guard check for 6184 rational return families: full stems + all possible four-digit tails.

Inputs are exact original gzip rows, no previous verifier imported. Two returning choices and fixed safe pad
are checked from exact suffix context. Internal forbidden factors in a stem allowed, but no new one.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from collections import Counter
from pathlib import Path
import gzip,json,hashlib
J=Q(5,19),Q(19,24)
DIG='123'; rules={'F': ('131','2132','2312','2313','3132'),'S':('131',)}
cap={'F':Q('4.099'),'S':Q('4.234')}
def mm(m,n):return tuple(sum(m[2*i+k]*n[2*k+j] for k in (0,1)) for i in (0,1) for j in (0,1))
@lru_cache(maxsize=None)
def cf(w):
 a,b,c,d=1,0,0,1
 for k in map(int,w):a,b,c,d=b,a+k*b,d,c+k*d
 return a,b,c,d
def mapv(m,x):a,b,c,d=m; return (a*x+b)/(c*x+d)
@lru_cache(maxsize=200000)
def image(w):return tuple(sorted(mapv(cf(w),x) for x in J))
def adj(m):a,b,c,d=m;return d,-b,-c,a
def det(m):a,b,c,d=m;return a*d-b*c
def no_new(old,new,bans):
 # Direct occurrences crossing the boundary or entirely new.
 w=old+new
 return not any(any(w.startswith(b,i) and i+len(b)>len(old) for i in range(max(0,len(old)-len(b)+1),len(w))) for b in bans)
def state(w,bans):return max((b[:i] for b in bans for i in range(len(b)) if w.endswith(b[:i])),key=len)
def pad_for(s,bans):
 return next(p for p in ('','1','2','3','11','33') if no_new(s,p+'2222',bans))
@lru_cache(maxsize=None)
def beginnings(a,b,p,n=4):
 # Return choices can be used arbitrarily often or stop with p2222 and binary tail.
 def go(w):
  if len(w)>=n:return {w[:n]}
  return go(w+a)|go(w+b)|{(w+p+'2222')[:n]}
 return tuple(sorted(go('')))
def guards():
 for d in DIG:
  l,h=image(d);assert J[0]<=l<h<=J[1]
 for k,bans in rules.items():
  R=2 if k=='F' else 1
  assert set(bans)=={b[::-1] for b in bans}
  arms=[''.join(s) for s in product(DIG,repeat=R)]
  mx=max(3+image(l)[1]+image(r)[1] for l,r in product(arms,repeat=2) if not any(b in l[::-1]+'3'+r for b in bans))
  assert mx<cap[k]
  states={b[:i] for b in bans for i in range(len(b))}
  for s,t in product(states,repeat=2):
   p,r=pad_for(s,bans),pad_for(t,bans)
   w=s+p+'2222'+(t+r)[::-1]
   assert not any(b in w for b in bans)
  print('guard',k,'bulk',mx,'states',len(states),flush=True)
def check_row(row):
 t,kind,u,v,a,b,c,d=row.split();q=Q(t); lang={'X':'S','Y':'F'}.get(kind,kind); bans=rules[lang]; R=2 if lang=='F' else 1
 assert q-cap[lang]>=Q(1,1000)
 assert min(len(u),len(v))>=R and u[0]!='3' and v[0]!='3'
 all_ext=[]
 for P,A,B in [(u,a,c),(v,b,d)]:
  assert min(len(P),len(A),len(B))>0 and set(P+A+B)<=set(DIG)
  if kind in ('F','S'):assert not any(z in P for z in bans)
  s=state(P,bans);L=max(map(len,bans))-1
  suffix=P[-L:]
  # State tracks all proper prefixes; cross check direct new-bans and final state.
  for w in (A,B):assert no_new(suffix,w,bans) and state(P+w,bans)==s
  p=pad_for(s,bans)
  assert no_new(suffix,p+'2222',bans) and all('3' in z for z in bans)
  all_ext.append(beginnings(A,B,p))
 left,right=all_ext
 w=u[::-1]+'3'+v
 margins=[]
 # Explicit bound for *all* noncentral stem 3s (not only special exceptions),
 # using full fixed stem and any allowed four-digit outward prefixes. Independence permits max separately.
 for i,z in enumerate(w):
  if z!='3' or i==len(u):continue
  l=w[:i][::-1];r=w[i+1:]
  h=3+max(image(l+x)[1] for x in left)+max(image(r+y)[1] for y in right)
  assert h<=q-Q(1,1000),(t,kind,i,h)
  margins.append(q-h)
 # Projective identity and nonlinearity from independent matrix recurrence.
 q0=q-3;T=mm(adj(cf(v)),mm((-q0.denominator,q0.numerator,0,q0.denominator),cf(u)))
 for g,h in [(a,b),(c,d)]:
  x,y=mm(T,cf(g)),mm(cf(h),T)
  assert x==y or x==tuple(-j for j in y)
  assert det(cf(g+g))==det(cf(h+h))==1
 A,B=cf(a+a),cf(c+c)
 co=abs(det(tuple(x-y for x,y in zip(mm(A,B),mm(B,A)))))
 assert co>0
 i,j=image(a+a),image(c+c)
 assert i[1]<j[0] or j[1]<i[0]
 assert min(i+j)>J[0] and max(i+j)<J[1]
 return q,kind,min(margins,default=Q(1)),len(margins),co
if __name__=='__main__':
 import sys
 goals={Q(int(p),int(n)) for p,n in (line.split() for line in Path('goals.txt').read_text().splitlines())}
 expected={Q(p,n) for n in range(221,301) for p in range((41*n+9)//10,4312*n//1000+1) if Q(p,n).denominator==n}
 assert goals==expected and len(expected)==2685
 guards(); rows=[]; seen=set()
 files=sys.argv[1:] or sorted(Path('.').glob('pairs-[0-9][0-9].txt'))
 for file in files:
  for line in Path(file).read_text().splitlines():
   t=Q(line.split()[0]); assert t in goals and t not in seen
   out=check_row(line);seen.add(t);rows.append(out)
 assert seen==goals
 print(json.dumps(dict(total=len(rows),goals=len(goals),language=dict(Counter(x[1] for x in rows)),stem_centers=sum(x[3] for x in rows),min_stem_margin=str(min((x[2] for x in rows),default=Q(1))),nonlinearity_min=min((x[4] for x in rows),default=0),failed=[],pending=[]),indent=2))
