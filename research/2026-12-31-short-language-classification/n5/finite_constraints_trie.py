from itertools import product
from fractions import Fraction as F
from math import prod
import json,sys,time
L=int(sys.argv[1]);R=int(sys.argv[2]);cap=F(sys.argv[3]);t=time.time()
words=lambda n:(''.join(w) for w in product('123',repeat=n))
orb=lambda w:min(w,w[::-1])
orbits=sorted(set(map(orb,words(L)))-set(map(orb,(''.join(w) for w in product('12',repeat=L)))))
idx={w:i for i,w in enumerate(orbits)}
def bound(w):
 a,b,c,d=1,0,0,1
 for k in map(int,w):a,b,c,d=b,a+k*b,d,c+k*d
 return min(F(b,d),F(a+b,c+d))
S=[(w,bound(w)) for w in words(R)]
# symmetry l/r, exact lower signs from fractions
cons={};tot=0
for i,(l,x) in enumerate(S):
 for r,y in S[i:]:
  if 3+x+y<=cap:continue
  tot+=1;w=l[::-1]+'3'+r
  m=0
  for j in range(len(w)-L+1):
   q=orb(w[j:j+L]);
   if q in idx:m|=1<<idx[q]
  assert m
  cons.setdefault(m,w)
mins=[]
for m in sorted(cons,key=lambda x:(x.bit_count(),x)):
 if not any(k&m==k for k in mins):mins.append(m)
# enumerate minimal hitting sets incrementally, pruning supersets
def contains(node,x):
 if -1 in node:return True
 return any((x&b) and contains(c,x) for b,c in node.items())
def insert(node,x):
 while x:
  b=x&-x;x-=b;node=node.setdefault(b,{})
 node[-1]={}

P=[0];maxsize=0;processed=0
for m in mins:
 Q=set()
 for x in P:
  if x&m:Q.add(x);continue
  j=m
  while j:
   b=j&-j;j-=b;Q.add(x|b)
 P=[];trie={}
 for x in sorted(Q,key=lambda x:(x.bit_count(),x)):
  if not contains(trie,x):P.append(x);insert(trie,x)
 processed+=1
 maxsize=max(maxsize,len(P))
 if processed%20==0:print('edges',processed,'minimal hitting sets',len(P),flush=True)
 if len(P)>50000:break
print('L,R',L,R,'orbits',len(orbits),'unsafe windows',tot,'unique cons',len(cons),'minimum cons',len(mins),'max nodes',maxsize,'partial',processed,'solutions',len(P),'sec',time.time()-t)
json.dump(dict(L=L,R=R,cap=str(cap),orbits=orbits,constraints=[(m,cons[m]) for m in mins],masks=P,processed=processed,unsafe_windows=tot,unique_constraints=len(cons)),open(f'constraints-{L}-{R}-{sys.argv[3]}.json','w'),indent=2)
