"""Exploratory rank only. exact-scale.cpp checks the selected pairs separately."""
from itertools import product
from math import acosh,log1p
from pathlib import Path
from json import dumps
from time import monotonic
NMAX=1<<19
words={'A':'12221'*2,'B':'1221122'*2}
def tr(w):
 a,b,c,d=1,0,0,1
 for k in ''.join(words[c] for c in w):
  a,b,c,d=b,a+int(k)*b,d,c+int(k)*d
 return a+d
traces={}
for n in range(1,5):
 for s in map(''.join,product('AB',repeat=n)):traces.setdefault(tr(s),s)
# Ordinary cyclic rotations may have the same trace; one representative suffices.
def probe(k,A,B):
 p=sorted((n*A)%B for n in range(k+1))+[B]
 return max(y-x for x,y in zip(p,p[1:]))
def score(K,A,B,df,R):
 return int(K*A/B)*B
def options():
 for Ta,x in traces.items():
  for Tb,y in traces.items():
   if Ta==Tb:continue
   A,B=2*acosh(Ta/2),2*acosh(Tb/2)
   yield A,B,x,y,Ta,Tb
out=[]
for D in (10,100,1000,10000):
 R=log1p(1/D); best=float('inf'); found=[]
 for A,B,x,y,Ta,Tb in options():
  k=32
  while k<=NMAX and k*A<B+best:
   m=probe(k,A,B)
   if m<R:
    z=score(k,A,B,D,R)
    cand=(z,x,y,Ta,Tb,k,m)
    found.append(cand)
    best=min(best,z)
    break
   k*=2
 row=min(found) if found else None
 out.append(dict(den=D,best=row,count=len(found)))
 print(out[-1],flush=True)
Path('scale-choice.json').write_text(dumps(out,indent=2)+'\n')
