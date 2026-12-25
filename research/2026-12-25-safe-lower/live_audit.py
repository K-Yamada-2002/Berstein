#!/usr/bin/env python3
"""Independent live-language inclusion and finite-window guard audit."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,sys,hashlib
ABC='123';J=(F(1,4),F(4,5))
def box(w):
 a,b=J
 for x in w[::-1]:a,b=1/(int(x)+b),1/(int(x)+a)
 return a,b
def graph(B):
 P={''}|{w[:i] for w in B for i in range(1,len(w))}
 def step(s,d):
  t=s+d
  if any(t.endswith(w)for w in B):return None
  return max((p for p in P if t.endswith(p)),key=len)
 S=[''];K={''};E={}
 for s in S:
  row={}
  for d in ABC:
   t=step(s,d)
   if t is not None:
    row[d]=t
    if t not in K:K.add(t);S.append(t)
  E[s]=row
 # Bi-infinite live automaton; no assumptions about transient states.
 V=set(S)
 while True:
  inn={t for s in V for t in E[s].values()if t in V}
  out={s for s in V if any(t in V for t in E[s].values())}
  T=inn&out
  if T==V:break
  V=T
 E={s:{d:t for d,t in E[s].items()if t in V}for s in sorted(V)}
 s=''; 
 for d in '2'*(max(map(len,B))+1):s=step(s,d)
 assert s in E and E[s]['2']==s
 def walk(s):
  queue=[s];paths={s:''}
  for v in queue:
   for d,t in E[v].items():
    if t not in paths:paths[t]=paths[v]+d;queue.append(t)
  return paths
 reach=walk(s);assert set(reach)==V
 back={t:walk(t)[s] for t in V};assert len(back)==len(V)
 return E,s,reach,back
def inclusion(B,C):
 E,s,reach,back=graph(B)
 for w in C:
  for t,row in E.items():
   v=t
   for d in w:
    v=E[v].get(d)
    if v is None:break
   if v is not None:
    cyc=reach[t]+w+back[v]
    assert cyc
    # periodic witness check every start position, enough repetitions
    x=cyc*((max(map(len,B+C))+len(cyc)-1)//len(cyc)+2)
    assert not any(b in x for b in B) and w in x
    return dict(included=False,forbidden=w,cycle=cyc,live_states=len(E),reach_prefix=reach[t],return_suffix=back[v])
 return dict(included=True,live_states=len(E),checked_words=len(C))
def guard(B,depth,cap):
 assert set(B)=={b[::-1]for b in B}
 # Independently enumerate legal balanced windows with explicit alternating recursion.
 # Tail interval from J, not the discovery generator.
 n=0;hi=F(0);st=[('','')]
 while st:
  l,r=st.pop();w=l[::-1]+'3'+r
  if any(b in w for b in B):continue
  u=3+box(l)[1]+box(r)[1]
  if u<=cap:hi=max(hi,u);n+=1;continue
  assert len(l)<depth or len(r)<depth,(w,u)
  if len(l)<=len(r):st.extend((l+d,r)for d in ABC)
  else:st.extend((l,r+d)for d in ABC)
 assert hi<=cap
 return dict(cap=str(cap),terminal_safe=n,upper=str(hi),depth=depth)
def main():
 CP26=['11131112','11131113','1312','1313','21113111','2131','31113111','3131'];F5=['1312','2131','1313','3131','1113111']
 results=[]
 for name in sys.argv[1:]:
  j=json.loads(Path(name).read_text());B=j['bans'];cap=F(j['cap']);d=j['radius']
  E,s,reach,back=graph(B)
  r=dict(name=name,sha256=hashlib.sha256(Path(name).read_bytes()).hexdigest(),safe=guard(B,d,cap),states=len(E),edges=sum(map(len,E.values())),root=s,maximum_connector=max(map(len,back.values())),cp26_inside=inclusion(CP26,B),inside_cp26=inclusion(B,CP26),f5_inside=inclusion(F5,B),inside_f5=inclusion(B,F5))
  results.append(r)
 print(json.dumps(results,indent=2))
if __name__=='__main__':main()
