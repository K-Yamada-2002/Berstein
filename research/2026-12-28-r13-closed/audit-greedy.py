"""Exact equality of old and new root extrema as infinite greedy words.

A paired-state+parity cycle proves all subsequent greedy digits agree,
not merely that a finite numeric enclosure happens to agree.
"""
from pathlib import Path
import json
P=Path(__file__).resolve().parent
old=json.load(open(P/'hazel-language.json'))['bans'];new=json.load(open(P/'language.json'))['bans']
assert set(old)<=set(new) and {w[::-1] for w in new}==set(new)
def automaton(B):
 L=max(map(len,B))-1;states=[''];seen={''};E={}
 for s in states:
  d={}
  for c in '123':
   t=s+c
   if any(t.endswith(w)for w in B):continue
   v=t[-L:];d[c]=v
   if v not in seen:seen.add(v);states.append(v)
  E[s]=d
 live=set(states)
 while True:
  x={s for s in live if any(v in live for v in E[s].values())}
  if x==live:break
  live=x
 return {s:{c:t for c,t in E[s].items()if t in live}for s in live}
def follow(E,w):
 s=''
 for d in w:s=E[s][d]
 return s
O=automaton(old);N=automaton(new);res=[]
for r in json.load(open(P/'roots.json'))['roots']:
 for w in r['pair']:
  for wantmin in (True,False):
   s,t=follow(O,w),follow(N,w);parity=0;j=0;seen={}
   while (s,t,parity)not in seen:
    seen[s,t,parity]=j
    choose=max if (parity==0)==wantmin else min
    a,b=choose(O[s]),choose(N[t]);assert a==b,(r['row'],w,wantmin,j,a,b)
    s,t=O[s][a],N[t][b];parity^=1;j+=1
   k=seen[s,t,parity];res.append(dict(row=r['row'],prefix=w,tail_min=wantmin,preperiod=k,period=j-k,compared_digits=j))
assert len(res)==28
print(json.dumps(dict(old_states=len(O),new_states=len(N),records=res,total_compared_digits=sum(x['compared_digits']for x in res),status='PASS exact infinite greedy equality')))
