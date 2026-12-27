"""Independent length-six interior suffix width obstruction.
Use literal source paths of length one or two followed by the proposed
six-symbol monitored word; no import from old Controller.width_bounds."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
chart,layers,plan=map(Path,sys.argv[1:])
L=chart.read_text().splitlines();N,W,D,T,Q=map(int,L[0].split())
S=[list(map(int,l.split()))for l in L[1:N+1]]
cuts=list(map(int,L[N+1].split()));part=list(map(int,L[N+2].split()))
adj=[x[:3] for x in S];mask={int(i):v for i,v in json.loads(layers.read_text())['active'].items()}
threshold=F(cuts[0],Q)
words=json.loads(plan.read_text())['words']
def M(w):
 a,b,c,d=1,0,0,1
 for x in w:a,b,c,d=b,a+b*x,d,c+d*x
 return a,b,c,d
def bounds(src,w,t):
 _,_,_,lo,hi,m0,m1,M0,M1=S[src]
 _,_,_,_,_,u0,u1,v0,v1=S[t]
 lo,hi,m0,m1,M0,M1,u0,u1,v0,v1=map(lambda x:F(x,Q),(lo,hi,m0,m1,M0,M1,u0,u1,v0,v1))
 a,b,c,d=M(w)
 def width(qn,qd,ml,Ml,mden,Mden,u,v,ud,vd):
  return (v-u)*(1+qn*ml)*(1+qn*Ml)/((Mden-mden)*((c+qd*a)*ud+d+qd*b)*((c+qd*a)*vd+d+qd*b))
 low=width(lo,hi,m0,M0,m0,M1,u1,v0,u1,v1)
 high=width(hi,lo,m1,M1,m1,M0,u0,v1,u0,v0)
 assert 0<low<=high
 return low,high
def paths(src,n):
 if not n:yield (),src
 else:
  for d,j in enumerate(adj[src],1):
   if j<0:continue
   for w,h in paths(j,n-1):yield (d,)+w,h
other={}
for k in [7,8]:
 for src in range(N):
  for n in range(9-k):
   for w,j in paths(src,n):
    for t in (j,part[j]):
     if t<0:continue
     lo,_=bounds(src,w,t)
     other[k,t]=min(other.get((k,t),F(2)),lo)
out=[]
for origin,text in words:
 if len(text)!=10:continue
 w=tuple(map(int,text[:6]));i=origin
 for d in w:
  assert mask.get(i,0)&(1<<d);i=adj[i][d-1]
 targets=[t for t in (i,part[i])if t>=0 and mask.get(t,0)&(1<<int(text[6]))]
 entries=[];np=0
 for k in (7,8):
  for src in range(N):
   for pref,j in paths(src,k-6):
    if j!=origin:continue
    np+=1
    for t in targets:
     _,upper=bounds(src,pref+w,t)
     for b in range(N):
      if (k,b) not in other:continue
      ratio=upper/(threshold*other[k,b]);entries.append((ratio,src,pref,t,b))
 assert entries
 best=max(entries)
 assert best[0]<threshold
 out.append(dict(origin=origin,word=text,prefix6=text[:6],landing_states=targets,prepaths=np,ratio_tests=len(entries),max_upper=str(best[0]),max_upper_float=float(best[0]),minimum_legal_ratio=str(threshold),minimum_legal_ratio_float=float(threshold),worst_prepath=[best[1],list(best[2]),best[3],best[4]],no_p4_flag=True))
print(json.dumps(out,indent=2))
