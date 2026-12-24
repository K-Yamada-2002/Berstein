"""Exact safe sofic envelope allowing mode A/B changes only after K twos.
Nondeterministic labeled edges represent both choices (same digit).
The global Markov cap is obtained by exhaustive central edges and
alternating greedy extremal tails in forward/reversed subset graphs.
Finite 70-digit hulls are exact rational enclosures.
"""
from fractions import Fraction as F
from functools import lru_cache
from collections import deque,defaultdict
from pathlib import Path
import json,sys,os
sys.path.insert(0,str(Path(os.environ['BERSTEIN_RESEARCH'])/'2026-12-19-kf-obstructions'))
from language import Language,cf_outer
cfg=json.loads(Path(__file__).with_name('low-cap.json').read_text())
A=tuple(cfg['results'][0]['bans']);B=tuple(cfg['results'][1]['bans']);target=F(cfg['cap'])
alphabet=(1,2,3)
def digits(w):return tuple(map(int,w))
L=[Language(alphabet,map(digits,x))for x in (A,B)]
def build(K):
 # NFA vertices track current local DFA state and length of recent 2-run.
 # At digit 2 completing K, optional switching resets the other automaton
 # to the actual legal prefix of K twos.
 hubs=[q.scan((2,)*K)for q in L];assert all(x is not None for x in hubs)
 initial=[(i,L[i].initial_state,0)for i in range(2)]
 graph={};queue=deque(initial);seen=set(initial)
 while queue:
  v=queue.popleft();i,p,c=v;g={}
  for a in alphabet:
   q=L[i].step(p,a)
   if q is None:continue
   t=min(K,c+1)if a==2 else 0
   opts={(i,q,t)}
   if t==K:opts.add((1-i,hubs[1-i],t))
   g[a]=opts
   for u in opts:
    if u not in seen:seen.add(u);queue.append(u)
  graph[v]=g
 # trim to bi-extendable core (outgoing and incoming surviving).
 V=set(graph)
 while True:
  inc=set();out=set()
  for v in V:
   for d,S in graph[v].items():
    ok=S&V
    if ok:out.add(v);inc|=ok
  nxt=out&inc
  if nxt==V:break
  V=nxt
 assert V
 G={v:{a:frozenset(S&V)for a,S in graph[v].items()if S&V}for v in V}
 # All vertices mutually reachable: verify strongly connected.
 p=min(V);reach={p}
 while 1:
  nxt=reach|{u for v in reach for S in G[v].values() for u in S}
  if nxt==reach:break
  reach=nxt
 assert reach==V
 reverse={v:defaultdict(set)for v in V}
 for v,g in G.items():
  for a,S in g.items():
   for u in S:reverse[u][a].add(v)
 R={v:{a:frozenset(S)for a,S in g.items()}for v,g in reverse.items()}
 reach={p}
 while 1:
  nxt=reach|{u for v in reach for S in R[v].values()for u in S}
  if nxt==reach:break
  reach=nxt
 assert reach==V
 return G,R
def extremal(graph,states,maximum=True,depth=70):
 word=[];S=frozenset(states)
 for n in range(depth):
  choices={a for v in S for a in graph[v]}
  a=(min(choices)if (n%2==0)==maximum else max(choices))
  S=frozenset(u for v in S for u in graph[v].get(a,()))
  assert S;word.append(a)
 return tuple(word)
def cap(G,R):
 forward={v:extremal(G,[v])for v in G};back={v:extremal(R,[v])for v in G}
 f={v:cf_outer(w)for v,w in forward.items()};b={v:cf_outer(w)for v,w in back.items()}
 bestlo=None;besthi=None;witness=None;n=0
 for v,g in G.items():
  for a,S in g.items():
   for u in S:
    n+=1;l=a+b[v][0]+f[u][0];h=a+b[v][1]+f[u][1]
    if bestlo is None or l>bestlo:bestlo=l
    if besthi is None or h>besthi:besthi=h;witness=(v,a,u)
 v,a,u=witness
 return bestlo,besthi,n,dict(left=''.join(map(str,back[v])),digit=a,right=''.join(map(str,forward[u])),source=str(v),target=str(u))
def determinize(G):
 # Deterministic presentation of the one-sided language from arbitrary
 # bi-extendable start. Including all core states is a union over legal pasts.
 initial=frozenset(G);todo=deque([initial]);seen={initial};out={}
 while todo:
  S=todo.popleft();q=[]
  for a in alphabet:
   T=frozenset(u for v in S for u in G[v].get(a,()))
   q.append(T if T else None)
   if T and T not in seen:seen.add(T);todo.append(T)
  out[S]=tuple(q)
 # Restrict to bilaterally recurrent subset states; minimize continuation
 # automaton by equality of transition signatures (same method as Chart).
 live=set(out)
 while 1:
  nxt={t for s in live for t in out[s]if t is not None}
  assert nxt<=live
  if nxt==live:break
  live=nxt
 assert live
 labels={u:0 for u in live}
 while True:
  d={};new={}
  for u in sorted(live,key=lambda x:sorted(x)):
   sig=tuple(labels.get(t,-1)for t in out[u]);new[u]=d.setdefault(sig,len(d))
  if new==labels:break
  # stabilization by partition count and equivalence; deterministic order
  if len(set(new.values()))==len(set(labels.values())):labels=new;break
  labels=new
 return len(out),len(live),len(set(labels.values()))
def main():
 for K in range(1,7):
  G,R=build(K);l,h,n,w=cap(G,R);total,live,minimized=determinize(G)
  print(json.dumps(dict(K=K,nfa_states=len(G),edges=n,det_total=total,det_live=live,det_min=minimized,
   lower=str(l),upper=str(h),lower_decimal=float(l),upper_decimal=float(h),safe=h<target,witness_exceeds=l>target,extremal=w)),flush=True)
if __name__=='__main__':main()
