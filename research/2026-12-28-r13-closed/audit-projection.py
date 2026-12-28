"""Independent exact physical root projection. Raw prefix automaton; no Chart
or transfer implementation imported. Guard is separately established in the
literal audit; this checker establishes the inward endpoints and ratio."""
from fractions import Fraction as F
from collections import deque
from pathlib import Path
import json,sys
p=Path(sys.argv[1]);j=json.load(open(sys.argv[2]));cfg=json.load(open(Path(__file__).with_name('language.json')))
B=cfg['bans'];prefix={''}|{w[:i]for w in B for i in range(1,len(w))}
def step(s,d):
 t=s+d
 if any(t.endswith(w)for w in B):return None
 return max((w for w in prefix if t.endswith(w)),key=len)
states=[''];seen={''};E={}
for s in states:
 E[s]={d:t for d in '123' if (t:=step(s,d)) is not None}
 for t in E[s].values():
  if t not in seen:seen.add(t);states.append(t)
# All automaton states can access the all-two hub.
s=''
for d in '2'*max(map(len,B)):s=E[s][d]
assert E[s]['2']==s
R={s:[]for s in states}
for u,M in E.items():
 for v in M.values():R[v].append(u)
queue=[s];seen={s}
for u in queue:
 for v in R[u]:
  if v not in seen:seen.add(v);queue.append(v)
assert seen==set(states)
def image(w,I):
 p,a,q,b=0,1,1,0
 for c in map(int,w):p,a,q,b=c*p+a,p,c*q+b,q
 v=[(p+a*t)/(q+b*t)for t in I]
 return min(v),max(v)
def ends(w):
 s=''
 for d in w:s=E[s][d]
 out=[]
 for wantmin in (True,False):
  t=s;tail=''
  for i in range(100):
   d=(max if (i%2==0)==wantmin else min)(E[t]);tail+=d;t=E[t][d]
  out.append(image(w+tail,(F(0),F(1))))
 if len(w)%2:out.reverse()
 lo,hi=out;return lo,hi,(hi[0]-lo[1],hi[1]-lo[0])
A=ends('1211122');C=ends('1122121');assert A[2][0]>C[2][1]>0
ls=(p/'chart').read_text().splitlines();N,W,D,T,Q=map(int,ls[0].split());assert j['row']==757117 and (N,W,D)==(56,419,208)
cuts=[F(int(x),Q)for x in ls[N+1].split()];k=j['row']%W
rat=C[2][0]/A[2][1],C[2][1]/A[2][0];assert cuts[k*T]<=rat[0]<=rat[1]<=cuts[(k+1)*T]
r=[]
for b in j['bands']:
 a,z=b['normalized'];l,h=F(D-z,D),F(D-a,D)
 lo=3+sum((1-l)*u[0][1]+l*u[1][1]for u in (A,C))
 hi=3+sum((1-h)*u[0][0]+h*u[1][0]for u in (A,C))
 v,w=map(F,b['physical']);assert lo<=v<w<=hi
 r.append(dict(normalized=[a,z],projection_ok=True))
print(json.dumps(dict(states=len(states),all_reach_two_hub=True,ratio_bin=k,ratio_verified=True,records=r,scope='inward physical projection only; no closure'),indent=2))
