"""Independent raw-context and rational interval dynamic-program audit.

No Language class, suffix automaton, greedy period or primary code imported.
Retain literal last max-ban-length-1 digits of the current mode; reset at
each permitted 2^K switch. Trim vertices with no past/future. Compute min
and max finite CF tail intervals by exact recursive monotonicity (not
lexicographic greedy). A separate raw graph evaluator checks SFT envelopes.
"""
import json,sys,os
from pathlib import Path
from fractions import Fraction as F
from collections import deque,defaultdict
cfg=json.loads((Path(__file__).with_name('config.json')).read_text())
a=tuple(cfg['A']);b=tuple(cfg['B']);target=F('4.311899782449943131')
ABC=(1,2,3)
def words(bans):return tuple(tuple(map(int,w)) for w in bans)
def raw_graph(K,bansA,bansB=None):
 bans=[words(bansA)]if bansB is None else [words(bansA),words(bansB)]
 lens=[max(map(len,B))-1 for B in bans]
 initial=[(i,(),0)for i in range(len(bans))]
 todo=deque(initial);seen=set(initial);G={}
 while todo:
  v=todo.popleft();i,p,c=v;E={}
  for d in ABC:
   q=p+(d,)
   if any(q[-len(w):]==w for w in bans[i]):continue
   t=min(K,c+1)if d==2 else 0
   S={(i,q[-lens[i]:],t)}
   if len(bans)==2 and t==K:
    reset=(2,)*min(K,lens[1-i])
    S.add((1-i,reset,t))
   E[d]=S
   for u in S:
    if u not in seen:seen.add(u);todo.append(u)
  G[v]=E
 V=set(G)
 while True:
  in_set=set();out_set=set()
  for v in V:
   for d,S in G[v].items():
    U=S&V
    if U:out_set.add(v);in_set|=U
  U=in_set&out_set
  if U==V:break
  V=U
 assert V
 G={v:{a:S&V for a,S in G[v].items()if S&V}for v in V}
 R={v:defaultdict(set)for v in V}
 for v,E in G.items():
  for a,S in E.items():
   for u in S:R[u][a].add(v)
 return G,R
def tails(G,depth):
 # For each source vertex, enclose minimum and maximum over infinite
 # continuation. Base loose [0,1]; inversion reverses order.
 x={v:(F(0),F(1),F(0),F(1))for v in G}
 for _ in range(depth):
  z={}
  for v,E in G.items():
   # Current intervals x[u]=(min_lo,min_hi,max_lo,max_hi)
   vals=[(1/(d+x[u][3]),1/(d+x[u][2]),1/(d+x[u][1]),1/(d+x[u][0]))for d,S in E.items()for u in S]
   z[v]=(min(t[0]for t in vals),min(t[1]for t in vals),max(t[2]for t in vals),max(t[3]for t in vals))
  x=z
 return x
def check(G,R,depth):
 l=tails(R,depth);r=tails(G,depth)
 hits=[(d+l[v][2]+r[u][2],d+l[v][3]+r[u][3])for v,E in G.items()for d,S in E.items()for u in S]
 lo=max(x[0]for x in hits);hi=max(x[1]for x in hits)
 return dict(vertices=len(G),edges=len(hits),depth=depth,lower=str(lo),upper=str(hi),lower_dec=float(lo),upper_dec=float(hi),safe=hi<target,unsafe=lo>target)
def main():
 for K in (1,2):
  G,R=raw_graph(K,a,b);print(json.dumps(dict(K=K,**check(G,R,50))),flush=True)
 for name in sys.argv[1:]:
  rec=json.loads(Path(name).read_text());G,R=raw_graph(0,rec['bans'])
  print(json.dumps(dict(n=rec['n'],symmetric=rec['symmetric'],**check(G,R,50))),flush=True)
if __name__=='__main__':main()
