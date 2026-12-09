"""Search for an omitted point of a fixed outward-language central sum."""
from functools import lru_cache
from fractions import Fraction as F
import json,sys
M=json.load(open(sys.argv[1]));A='123'; B=M.get('bans',M.get('forbidden'));U,V=sys.argv[2].split('/')
P=sorted({''}|{w[:j]for w in B for j in range(1,len(w)) if all(z not in w[:j]for z in B)},key=lambda x:(-len(x),x))
def state(w):return next(s for s in P if w.endswith(s))
G={p:{d:state(p+d)for d in A if all(z not in p+d for z in B)}for p in P}
while any(not e for e in G.values()):
 Q={p for p in G if G[p]};G={p:{d:q for d,q in G[p].items()if q in Q}for p in Q}
S=10**27;ceil=lambda a,b:-(-a//b)
Y={p:(S//4,4*S//5)for p in G}
for _ in range(55):
 Y={p:(min(S*S//(int(d)*S+Y[q][1])for d,q in E.items()),max(ceil(S*S,int(d)*S+Y[q][0])for d,q in E.items()))for p,E in G.items()}
@lru_cache(maxsize=50000)
def box(w,p):
 l,h=Y[p]
 for d in reversed(w):l,h=S*S//(int(d)*S+h),ceil(S*S,int(d)*S+l)
 return l,h
def screen(lo,hi,n):
 stack=[(U,state(U),V,state(V))]; visits=open_=0;L=H=None
 while stack and visits<n:
  a,p,b,q=stack.pop();visits+=1;o,r=box(a,p);s,t=box(b,q)
  low,high=3*S+o+s,3*S+r+t
  if high<lo:L=max(L or 0,high);continue
  if low>hi:H=min(H or 10*S,low);continue
  if len(a)>=39 and len(b)>=39:open_+=1;continue
  if len(b)>=39 or len(a)<39 and r-o>=t-s:stack.extend((a+i,k,b,q)for i,k in G[p].items())
  else:stack.extend((a,p,b+i,k)for i,k in G[q].items())
 return visits,len(stack)+open_,[str(F(L,S)),str(F(H,S))]if not stack and not open_ and L is not None and H is not None else None
lo,hi=map(F,sys.argv[3:5])
for i in range(1,int(sys.argv[5])):
 t=lo+(hi-lo)*F(i,int(sys.argv[5]));a=t*S
 n,k,gap=screen(a.numerator//a.denominator,ceil(a.numerator,a.denominator),14000)
 print(json.dumps(dict(point=str(t),visited=n,unresolved=k,gap=gap)),flush=True)
