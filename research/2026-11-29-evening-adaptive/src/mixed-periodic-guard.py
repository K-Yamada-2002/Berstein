"""Exact periodic all-position control for explicit mixed-language raw points."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from functools import cache
import json
R=24
@cache
def bnd(w):
 a,b=Q(1,4),Q(4,5)
 for d in w[::-1]:a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
@cache
def val(w):
 a,b=bnd(w[:R][::-1]);c,d=bnd(w[R+1:]);return int(w[R])+a+c,int(w[R])+b+d
seps=['222','1222','2221','3222','2223','12221','32223','12223','32221']
for ln in Path('mixed-arms.log').read_text().splitlines():
 z=json.loads(ln);target=Q('409999/100000' if z['tag']=='cross41' else '206411/50000')
 for i,w in enumerate(z['parts']):
  if w['result']!='attained_raw':continue
  (a,p),(b,q)=w['periods'];n=2*R//min(len(p),len(q))+2
  def word(k,s):
   u=(a+p*k)[::-1];return u+'3'+b+q*k+s,len(u)
  def windows(s,k):
   sr,m=word(k,s);g=sr[-R:]+sr+sr[:R]
   return {g[i:i+2*R+1] for i in range(len(sr)) if i!=m},g[m:m+2*R+1]
  kept=None
  for s in seps:
   A,c=windows(s,n)
   if val(c)[0]<=target or max(val(x)[1]for x in A)>=target: continue
   assert A==windows(s,n+1)[0]
   kept=dict(separator=s,noncenter_windows=len(A),mark_witness=val(c)[0]>target,all_n_at_least=n);break
  print(json.dumps(dict(arms=z['arms'],tag=z['tag'],part=i,periods=w['periods'],height=w['approx'],guard=kept)),flush=True)
