#!/usr/bin/env python3
"""Independent exact sharp Perron maximum audit for candidate symmetric bans."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path
import json,sys,hashlib
ABC='123'
def mat(w):
 a,b,c,d=1,0,0,1
 for k in map(int,w):a,b,c,d=b,a+k*b,d,c+k*d
 return a,b,c,d
def box(w):
 a,b=F(0),F(1)
 for d in w[::-1]:a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def audit(path,alg):
 B=json.loads(Path(path).read_text())['bans'];assert set(B)=={w[::-1]for w in B}
 L=max(map(len,B))-1
 a,b,s,d=alg;assert s==10 and d>0
 cap=(F(a,d),F(b,d))
 U=10**90;r=isqrt(10*U*U);lo,hi=F(r,U),F(r+1,U)
 c0,c1=sorted((cap[0]+cap[1]*lo,cap[0]+cap[1]*hi))
 assert c0>F(18,5)
 P={''}|{w[:i]for w in B for i in range(1,len(w))}
 def step(u,d):
  t=u+d
  if any(t.endswith(w)for w in B):return None
  return max((w for w in P if t.endswith(w)),key=len)
 # All legal finite words from empty; trim only dead ends in the future.
 S=[''];V={''};E={}
 for u in S:
  row={}
  for digit in ABC:
   v=step(u,digit)
   if v is not None:
    row[digit]=v
    if v not in V:V.add(v);S.append(v)
  E[u]=row
 live=set(V)
 while True:
  T={u for u in live if any(v in live for v in E[u].values())}
  if T==live:break
  live=T
 F0={u:{d:v for d,v in E[u].items()if v in live}for u in live}
 @lru_cache(None)
 def scan(w):
  u=''
  for d in w:
   u=step(u,d)
   if u is None:return None
  return u if u in live else None
 @lru_cache(None)
 def greedy(u,par):
  words=[];seen={}
  while (u,par)not in seen:
   seen[u,par]=len(words)
   digit=(max if par else min)(F0[u])
   words.append(digit);u=F0[u][digit];par^=1
  k=seen[u,par]
  return ''.join(words[:k]),''.join(words[k:])
 @lru_cache(None)
 def tape(w):
  u=scan(w)
  if u is None:return None
  p,v=greedy(u,len(w)%2)
  return w+p,v
 @lru_cache(None)
 def upper(w):
  s=tape(w)
  if s is None:return None
  p,v=s
  h=box((p+v*200)[:160])
  return h[1]
 def q10(t):
  p,v=t;A,B0,C,D=mat(v);disc=(D-A)**2+4*B0*C;root=isqrt(disc//10);assert root*root*10==disc
  x,y=F(A-D,2*C),F(root,2*C)
  a,b,c,d=mat(p);n0,n1=a*x+b,a*y;m0,m1=c*x+d,c*y
  z=m0*m0-10*m1*m1;assert z
  return ((n0*m0-10*n1*m1)/z,(n1*m0-n0*m1)/z)
 st=[('','')];pruned=0;visited=0;illegal=0;strict=0;winners=[]
 while st:
  l,r=st.pop();t=l[::-1]+'3'+r
  if any(w in t for w in B):illegal+=1;continue
  x,y=upper(l),upper(r);visited+=1
  if x is None or y is None or 3+x+y<c0:pruned+=1;continue
  if len(l)==len(r)==L:
   u,v=tape(l),tape(r)
   x,y=q10(u),q10(v);z=(3+x[0]+y[0],x[1]+y[1])
   # Near-cap leaves are tested exactly, never ignored due to rounding.
   if z!=cap:
    diff=(cap[0]-z[0],cap[1]-z[1]);bounds=sorted((diff[0]+diff[1]*lo,diff[0]+diff[1]*hi));assert bounds[0]>0,(t,z,cap);strict+=1
   else:
    # Verify all cyclic and central windows of a bi-infinite ultimately periodic witness.
    p,v0=u;q,v1=v
    left=(p+v0*(L+2))[::-1];right=q+v1*(L+2)
    word=left+'3'+right
    assert all(w not in word for w in B)
    winners.append([u,v])
   continue
  if len(l)<=len(r):st.extend((l+d,r)for d in ABC)
  else:st.extend((l,r+d)for d in ABC)
 assert winners
 return dict(path=path,bans_sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest(),algebraic=alg,cap_bracket=[str(c0),str(c1)],words_max_L=L+1,live_future_states=len(live),visited=visited,pruned=pruned,illegal=illegal,strict_leaves=strict,winners=winners)
if __name__=='__main__':
 cases={
  'safe-4.235-r5.json':[2035171645,-1489124,10,479826465],
  'safe-4.2369-r5.json':[758080,-2949,10,176790],
  'safe-4.2369-r6.json':[758080,-2949,10,176790],
  'safe-4.249-r5.json':[395,-4,10,90],
  'safe-4.2498-r5.json':[1976425,-1868,10,463755],
  'safe-4.2498-r6.json':[33001,-1155,10,6906]}
 print(json.dumps([audit(f,cases[f])for f in (sys.argv[1:]or cases)],indent=2))
