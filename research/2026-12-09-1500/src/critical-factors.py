from functools import cache
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys,json
x=json.load(open(sys.argv[1])); B=x['bans'];root=x['root'];C=x['critical'];A='123'
Z=10**24
def cuts(r,n):
 a,b=r['left'];c,d=r['right']
 p=a+b*((n+len(b)-1)//len(b)+2);q=c+d*((n+len(d)-1)//len(d)+2)
 s=p[::-1]+'3'+q
 return {s[k:k+n]for k in range(len(s)-n+1)}
def dfa(B):
 P=sorted({''}|{w[:i]for w in B for i in range(1,len(w))if all(z not in w[:i]for z in B)},key=lambda w:(-len(w),w))
 return {p:{d:next(q for q in P if (p+d).endswith(q))for d in A if all(z not in p+d for z in B)}for p in P}
def lens(G,n=21):
 v={s:0 for s in G};v['']=1
 for _ in range(n):
  u={s:0 for s in G}
  for i,E in G.items():
   for j in E.values():u[j]+=v[i]
  v=u
 return sum(v.values())
def cap(G,n=55):
 Q=set(G)
 while True:
  alive={j for i in Q for j in G[i].values() if j in Q}
  alive&={i for i in Q if any(j in Q for j in G[i].values())}
  if alive==Q:break
  Q=alive
 G={i:{d:j for d,j in G[i].items()if j in Q}for i in Q}
 # Pure-arm high bound: two one-sided tail intervals for each edge marked by 3.
 R={s:[]for s in G};T={s:list(E.items())for s,E in G.items()}
 for i,E in G.items():
  for d,j in E.items():R[j].append((d,i))
 def bounds(T):
  L={q:Z//4 for q in T}; H={q:4*Z//5 for q in T}
  # Dead states retain the full [1/4,4/5] bracket, safely overbounding.
  for _ in range(n):
   l,h=L.copy(),H.copy()
   for s,E in T.items():
    if not E:continue
    L[s]=min(Z*Z//(int(d)*Z+h[t])for d,t in E)
    H[s]=max(-(-Z*Z//(int(d)*Z+l[t]))for d,t in E)
  return L,H
 l,h=bounds(R);u,v=bounds(T)
 return max((3*Z+h[s]+v[t],s,t)for s,E in G.items()for d,t in E.items()if d=='3')
G=dfa(B); old=lens(G); skip={'212131','3111312','312121','312121213','1213111312','1311131212','3121212131'}
P={}
for n in range(3,20):
 for i,c in enumerate(C):
  X=cuts(c,n)
  if c['edge'][0][0]=='L':X={w[::-1]for w in X}
  for w in X:P[w]=P.get(w,0)|(1<<i)
R=[]
for w,t in sorted(P.items(),key=lambda w:(len(w[0]),w[0])):
 if t!=3 or w in skip or any(b in w for b in B) or any(w in r for r in root):continue
 H=dfa(B+[w]);x,s,t=cap(H)
 R.append(dict(w=w,length=len(w),states=len(H),loss=old-lens(H),bulk_hi=str(F(x,Z)),edge=[s,t]))
print(json.dumps(R,indent=2))
