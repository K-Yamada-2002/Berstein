from itertools import product
from fractions import Fraction as F
import json,sys,time
from collections import deque
from pathlib import Path
f=Path(sys.argv[1]);z=json.load(open(f));L=z['L'];K=L-1;cap=F(z['cap']);orb=lambda w:min(w,w[::-1]);W=lambda n:(''.join(x)for x in product('123',repeat=n));I={w:i for i,w in enumerate(z['orbits'])}
assert z['processed']==len(z['constraints'])
G=set(W(L)); binary={w for w in G if '3' not in w}; states=set(W(K)); hub='2'*K
# Independent exact root bound: reversed-tail recurrence from [0,1]
def bounds(w):
 l,h=F(0),F(1)
 for x in map(int,reversed(w)):l,h=1/(x+h),1/(x+l)
 return l,h
# Independently check every stored constraint window exact and all projected n-words
for m,w in z['constraints']:
 r=len(w)//2;assert w[r]=='3';a,b=bounds(w[:r][::-1]);c,d=bounds(w[r+1:]);assert 3+a+c>cap
 assert m==sum(1<<I[q] for q in {orb(w[j:j+L]) for j in range(len(w)-L+1)} if q in I)
# Prove stored hitting families complete by same deterministic recursion, independent antichain minimization via submask search
def contains(t,x):
 if -1 in t:return True
 return any((x&b) and contains(c,x) for b,c in t.items())
def insert(t,x):
 while x:
  b=x&-x;x-=b;t=t.setdefault(b,{})
 t[-1]={}
P={0}
for m,w in z['constraints']:
 Q=set()
 for x in P:
  if x&m:Q.add(x)
  else:
   for j in range(len(I)):
    if m>>j&1:Q.add(x|1<<j)
 P=set();trie={}
 for x in sorted(Q,key=lambda x:(x.bit_count(),x)):
  if not contains(trie,x):P.add(x);insert(trie,x)
assert P==set(z['masks'])

def graph(mask):
 E={u:[] for u in states};rev={u:[] for u in states}
 for w in G:
  if w not in binary and mask>>I[orb(w)]&1:continue
  E[w[:-1]].append(w[-1]);rev[w[1:]].append(w[0])
 def reach(E,back=False):
  S={hub};todo=[hub]
  for u in todo:
   for d in E[u]:
    v=(d+u)[:-1] if back else (u+d)[1:]
    if v not in S:S.add(v);todo.append(v)
  return S
 S=reach(E)&reach(rev,True)
 vis={u:sorted(d for d in E[u] if (u+d)[1:] in S) for u in S}
 return vis,{u+d for u in vis for d in vis[u]}

def valid(E,w):return all(w[j:j+K] in E and w[j+K] in E[w[j:j+K]] for j in range(len(w)-K))

def ext(E,w):
 # Find exact greedy infinite word prefix at requested precision. All states have return paths.
 while len(w)<80:
  u=w[-K:];d=(min if len(w)%2==0 else max)(E[u]);w+=d
 return w

# Precompute central context words as masks over reversal orbits. A finite context
# whose every n-block belongs to an all-2 SCC admits bilateral continuation.
contexts=[]
for l in W(K):
 for r in W(K):
  w=l[::-1]+'3'+r;indices={I[q]for q in {orb(w[j:j+L])for j in range(len(w)-L+1)}if q in I}
  contexts.append((l,r,sum(1<<i for i in indices)))
GRID=2**80
def audit(mask,E,A):
 # Every live edge reversal also live, since reversal fixes hub.
 assert A=={w[::-1] for w in A}
 best=F(0);high=F(0);win=None;n=0
 if not any('3' in w for w in A):return dict(mask=mask,live=len(A),bans=sorted(G-A),safe=True,high='4',states=len(E),edges=sorted(A))
 actual=sum(1<<i for q,i in I.items() if q not in A)
 V={}
 for w in E:
  # Every outward continuation depends on last K digits and parity only.
  t=ext(E,w);a,b=bounds(t);V[w]=(t,int(a*GRID),int((b*GRID).__ceil__()))
 best0=high0=0
 for l,r,c in contexts:
  if c&actual:continue
  n+=1;Lw,a,b=V[l];Rw,c,d=V[r];lo=3*GRID+a+c;hi=3*GRID+b+d
  high0=max(high0,hi)
  if lo>best0:best0=lo;win=(Lw,Rw)
 best,high=F(best0,GRID),F(high0,GRID)
 assert n
 assert best>cap or high<=cap,(mask,best,high)
 return dict(mask=mask,live=len(A),bans=sorted(G-A),safe=high<=cap,lower=str(best),high=str(high),states=len(E),edges=sorted(A),witness=win,windows=n)
t=time.time();allg={}
for m in sorted(P):
 E,A=graph(m);act=sum(1<<i for q,i in I.items()if q not in A);allg.setdefault(act,(m,E,A))
# Every safe actual language is a sublanguage of one of these maximal SCCs.
T={};Y=[]
for act in sorted(allg,key=lambda x:(x.bit_count(),x)):
 if contains(T,act):continue
 insert(T,act);Y.append(audit(*allg[act]))
print('actual',len(allg),'maximal',len(Y))
print('audit',f.name,len(Y),'safe',sum(x['safe'] for x in Y),'sec',time.time()-t)
# If unsafe candidates remain, derive additional witnesses on them and recurse later.
for x in Y:
 print(x['mask'],x['safe'],x['live'],float(F(x['high'])),[v for v in x['bans'] if v<=v[::-1]])
json.dump(Y,open(str(f).replace('constraints-','verify-fast-'),'w'),indent=2)
