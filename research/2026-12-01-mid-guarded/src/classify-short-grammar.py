from fractions import Fraction as Q
from functools import cache
from itertools import product,combinations
from collections import Counter
import json,sys
J=(Q(5,19),Q(19,24)); cap=Q(sys.argv[1]); depth=int(sys.argv[2])
A='123'
canon=lambda w:min(w,w[::-1])
cs=sorted({canon(''.join(w)) for w in product(A,repeat=3)})
idx={w:1<<i for i,w in enumerate(cs)}
@cache
def box(w):
 if not w:return J
 a,b=box(w[1:]);d=int(w[0]);return 1/(d+b),1/(d+a)
def minclauses(s):
 out=[]
 for k in sorted(s,key=int.bit_count):
  if not any(x&k==x for x in out):out.append(k)
 return out
clauses,necessary=set(),set()
witnesses=[]
for l,r in product(A,repeat=2):
 todo=[(l,r)]
 while todo:
  l,r=todo.pop()
  x,y=box(l);u,v=box(r)
  if 3+y+v<=cap:continue
  if min(len(l),len(r))>=depth:
   w=l[::-1]+'3'+r
   m=0
   for i in range(len(w)-2):m|=idx[canon(w[i:i+3])]
   clauses.add(m)
   if 3+x+u>cap:necessary.add(m);witnesses.append((m,w,str(3+x+u)))
  elif len(l)<=len(r):todo.extend((l+d,r)for d in A)
  else:todo.extend((l,r+d)for d in A)
suf=minclauses(clauses);near=minclauses(necessary)
def live_set(m):
 live=set(map(''.join,product(A,repeat=2)))
 while True:
  nxt={w for w in live if any(w[-1]+x in live and not (idx[canon(w+x)] & m) for x in A)}
  if nxt==live:return nxt
  live=nxt
def realbad(m):
 E=live_set(m)
 for mask,w,L in witnesses:
  if not (m&mask) and w[-2:] in E and w[:2][::-1] in E:return w,L
 return None
excluded={}
for q in range(3):
 for w in combinations(cs,q):
  m=sum(idx[z] for z in w)
  if not all(m&c for c in suf):
   v=realbad(m)
   assert v is not None,w
   excluded[','.join(w)]=v
Path=None
d={}
for n in range(4):
 out=Counter();passed=[];unknown=[]
 for w in combinations(cs,n):
  m=sum(idx[z] for z in w)
  prog='pass' if all(m&c for c in suf) else 'ambig' if all(m&c for c in near) else 'fail'
  out[prog]+=1
  if prog=='pass':passed.append(w)
  if prog=='ambig':unknown.append(w)
 d[n]=dict(result=dict(out),passed=passed,unknown=unknown)
print(json.dumps(dict(cap=str(cap),depth=depth,no_impossible_claim_for_fail=True,true_global_high_witnesses=excluded,upper_clause=len(suf),lower_clause=len(near),rows=d),indent=2))
