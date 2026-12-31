'''DFA quotient + next-digit restricted menus, exact rational chart.
Only deterministic future-equivalent states are merged; all past shapes
are enveloped using reverse paths on quotient (overapproximation).
'''
from fractions import Fraction as F
from pathlib import Path
import json,sys
Q=10**12
f,n,m,mode,out=sys.argv[1:];a=next(x for x in json.load(open(f)) if x['mask']==int(n));m=int(m);A=set(a['edges']);K=len(next(iter(A)))-1
S=['2'*K]+sorted({w[:-1]for w in A}-{'2'*K});I={w:i for i,w in enumerate(S)};E=[{d:I[(w+d)[1:]]for d in '123' if w+d in A} for w in S]
if mode.startswith('quotient'):
 P=[0]*len(S)
 while True:
  sig=[tuple(P[e[d]]if d in e else -1 for d in '123')for e in E];H={};P2=[H.setdefault(x,len(H))for x in sig]
  if P2==P:break
  P=P2
 D=[None]*len(H);names=['']*len(H)
 for i,e in enumerate(E):
  q={d:P[j]for d,j in e.items()};k=P[i];assert D[k] is None or D[k]==q;D[k]=q;names[k]+=S[i]+'-'
 E=D;S=names
else:P=list(range(len(S)))
N=len(S);R0=[[]for _ in S]
for i,e in enumerate(E):
 for d,j in e.items():R0[j].append((i,d))
def M(w):
 a,b,c,d=1,0,0,1
 for k in map(int,w):a,b,c,d=b,a+k*b,d,c+k*d
 return a,b,c,d
def val(M,x):a,b,c,d=M;return (a*x+b)/(c*x+d)
def tr(M):a,b,c,d=M;return a,c,b,d
def outer(a,b):return F(a*Q//1,Q),F(-((-b*Q)//1),Q)
B=[(F(1,4),F(4,5))]*N;R=B[:]
for _ in range(84):
 B=[outer(min(1/(int(d)+B[j][1])for d,j in e.items()),max(1/(int(d)+B[j][0])for d,j in e.items()))for e in E]
 R=[outer(min(1/(int(d)+R[j][1])for j,d in e),max(1/(int(d)+R[j][0])for j,d in e))for e in R0]
# Ensure directed rounded invariance at final stage, not just convergence.
for i,e in enumerate(E):
 for d,j in e.items():
  assert R[j][0]<=1/(int(d)+R[i][1])<=1/(int(d)+R[i][0])<=R[j][1]
  assert B[i][0]<=1/(int(d)+B[j][1])<=1/(int(d)+B[j][0])<=B[i][1]
subs=[[]for _ in S]
if mode.endswith('partial'):
 for i,e in list(enumerate(E)):
  if len(e)!=3:continue
  for ds in ('12','23'):
   sub={d:e[d] for d in ds};j=len(S);S.append(S[i]+ds);E.append(sub);B.append(outer(min(1/(int(d)+B[t][1])for d,t in sub.items()),max(1/(int(d)+B[t][0])for d,t in sub.items())));R.append(R[i]);subs[i].append(j);subs.append([])
# macro edges: zero steps permitted only unrestricted -> restricted; nonzero macro may end in a restricted menu.
with open(out,'w')as f:
 print(len(S),Q,file=f)
 for i,w in enumerate(S):
  moves=[];stack=[(i,'')]
  while stack:
   j,s=stack.pop()
   if s:moves.append((j,s,M(s)))
   for z in subs[j]:moves.append((z,s,M(s)))
   if len(s)<m:
    for d,t in E[j].items():stack.append((t,s+d))
  print('short_'+w,*[int(x*Q)for x in (*B[i],*R[i])],len(moves),file=f)
  for j,s,M0 in sorted(moves,key=lambda x:(len(x[1]),x[1],x[0])):
   assert all(B[i][0]<=val(M0,x)<=B[i][1]for x in B[j]);assert all(R[j][0]<=val(tr(M0),x)<=R[j][1]for x in R[i]);print(j,s or '~',*M0,file=f)
print(json.dumps(dict(raw=len(P),quotient=N,chart=len(S),menus=len(S)-N,root=P[0],mode=mode,macro=m)))
