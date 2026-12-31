'''Input: complete candidate audit from a necessary-clause exhaustion. Refine
unsafe maximal SCCs by actual high finite witness. Each branching is necessary
for any safe sublanguage; exact upper proof at termination.
'''
from pathlib import Path
from functools import lru_cache
import sys,json
p=sys.argv[1];audit_file=sys.argv[2];out=sys.argv[3]
# Load mathematical routines from verifier, independently check initial clauses.
source=Path('verify_scc.py').read_text().split('t=time.time();allg={}',1)[0]
exec(source)
Y=json.load(open(audit_file));P={sum(1<<i for q,i in I.items()if q not in x['edges'])for x in Y}
for x in Y:
 E,A=graph(x['mask']);assert sorted(A)==x['edges'];assert graph(sum(1<<i for q,i in I.items() if q not in A))[1]==A
cache={};steps=[];trace=[]
def actmask(A):return sum(1<<i for q,i in I.items()if q not in A)
@lru_cache(None)
def close(m):return actmask(graph(m)[1])
def minimal(X):
 T={};P=set()
 for m in sorted(X,key=lambda x:(x.bit_count(),x)):
  if contains(T,m):continue
  insert(T,m);P.add(m)
 return P
def allclauses(m,E,A):
 V={};clauses={}
 for w in E:
  t=ext(E,w);a,b=bounds(t);V[w]=(t,int(a*GRID),int((b*GRID).__ceil__()))
 for l,r,c in contexts:
  if c&m:continue
  u,a,b=V[l];v,c,d=V[r]
  if 3*GRID+a+c<=cap*GRID:continue
  # Find a shortest centered finite unsafe window of the greedy continuations.
  lo=(L+1)//2;hi=80
  while lo<hi:
   t=(lo+hi)//2;a0,_=bounds(u[:t]);b0,_=bounds(v[:t]);
   if 3+a0+b0>cap:hi=t
   else:lo=t+1
  t=lo;a0,_=bounds(u[:t]);b0,_=bounds(v[:t]);assert 3+a0+b0>cap
  w=u[:t][::-1]+'3'+v[:t];b=sum(1<<I[q]for q in {orb(w[k:k+L])for k in range(len(w)-L+1)}if q in I);assert b and not b&m
  clauses.setdefault(b,w)
 return clauses
for round in range(20):
 C={};unsafe=0
 for m in sorted(P):
  E,A=graph(m)
  if m not in cache:
   x=audit(m,E,A);cache[m]=(x,allclauses(m,E,A)if not x['safe']else {})
  x,D=cache[m]
  if x['safe']:continue
  unsafe+=1;assert D;C.update(D)
 if not unsafe:
  trace.append((round,0,0,len(P)));print(trace[-1],flush=True);break
 M=[]
 for m in sorted(C,key=lambda x:(x.bit_count(),x)):
  if not any(m&k==k for k in M):M.append(m)
 print('round',round,'unsafe',unsafe,'new clauses',len(M),flush=True)
 for m in M:
  new=set()
  for a in P:
   if a&m:new.add(a);continue
   j=m
   while j:
    b=j&-j;j-=b;new.add(close(a|b))
  P=minimal(new)
 steps.append(dict(clauses=[(m,C[m])for m in M],masks=sorted(P)))
 trace.append((round,unsafe,len(M),len(P)));print(trace[-1],flush=True)
 if len(P)>25000:break
json.dump(dict(complete=unsafe==0,trace=trace,steps=steps,final=[cache[m][0]for m in sorted(P)if m in cache],remaining_masks=sorted(P)),open(out,'w'),indent=2)
