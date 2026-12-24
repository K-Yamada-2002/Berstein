"""Classify contextual one-orbit relaxations of the Wave13 SFT.

Instead of adding a long synchronized excursion, allow individual two-sided
one-letter contexts of one old forbidden-word reversal orbit, keeping all
other old bans. Exhaust all masks, pruning unsafe supersets by monotonicity.
Caps are bounded using exact 26-digit rational greedy extrema.
All old words remain permitted since each new ban contains an old ban.
"""
from pathlib import Path
import sys,json,itertools
from collections import defaultdict
from fractions import Fraction as F
from switch_graph import Language,alphabet,cf_outer
from finite_type import suffix_graph,word_states
from sft_envelope import reverse
base=set(json.loads(Path('safe-envelope-9-sym.json').read_text())['bans'])
threshold=F('4.31185')
def graph(bans):return suffix_graph(Language(alphabet,(tuple(map(int,w)) for w in bans)))
def align(bans):return sorted(w for w in bans if not any(v!=w and v in w for v in bans))
def cap(G,n=26):
 R=reverse(G)
 # Maximal tails by alternating lexicographic search. Keep all current states.
 def arm(G,v):
  S={v};w=[]
  for k in range(n):
   ds={d for s in S for d in G[s]}
   d=(max if k%2 else min)(ds);w.append(d)
   S={t for s in S for t in G[s].get(d,())}
  return cf_outer(w)
 f={v:arm(G,v) for v in G}; b={v:arm(R,v) for v in G}
 lo=max(F(d)+b[v][0]+f[u][0] for v,E in G.items() for d,U in E.items() for u in U)
 hi=max(F(d)+b[v][1]+f[u][1] for v,E in G.items() for d,U in E.items() for u in U)
 return lo,hi
def orbits(xs):return sorted({min(x,x[::-1]) for x in xs})
def contains(G,w):return bool(word_states(G,tuple(map(int,w))))
def context_orbits(seed,remove):
 G=graph(seed)
 allctx={a+u+b for u in remove for a in '123' for b in '123'}
 return [v for v in orbits(allctx) if contains(G,v)]
def mk(bans,ctx,mask):
 s=set(bans)
 for i,c in enumerate(ctx):
  if not (mask>>i)&1:s|={c,c[::-1]}
 return align(s)
def scan_one(u):
 rm={u,u[::-1]};seed=base-rm;ctx=context_orbits(seed,rm)
 print(json.dumps(dict(type='start',u=u,ctx=ctx)),flush=True)
 good={0};bad=set();seen={0};records={};queue=[0]
 while queue:
  x=queue.pop(0)
  for i in range(len(ctx)):
   if x>>i&1:continue
   y=x|(1<<i)
   if y in seen:continue
   seen.add(y)
   if any((y&z)==z for z in bad):continue
   bans=mk(seed,ctx,y);G=graph(bans);lo,hi=cap(G)
   if lo<=threshold<=hi:lo,hi=cap(G,70)
   assert not lo<=threshold<=hi,(u,y)
   rec=dict(type='test',u=u,mask=y,bans=bans,states=len(G),edges=sum(len(S) for E in G.values() for S in E.values()),contexts=[c for c in ctx if contains(G,c)],lo=str(lo),hi=str(hi),safe=hi<threshold)
   records[y]=rec
   print(json.dumps(rec),flush=True)
   if rec['safe']:good.add(y);queue.append(y)
   else:bad.add(y)
 maxgood=[y for y in good if not any(z!=y and (y&z)==y for z in good)]
 for y in maxgood:
  if y==0:continue
  print(json.dumps(dict(records[y],type='max')),flush=True)
 print(json.dumps(dict(type='end',u=u,ctx=ctx,safe=len(good),unsafe=len(bad),classified=1<<len(ctx),maxmasks=maxgood,actual_tested=len(records))),flush=True)
if __name__=='__main__':
 print(json.dumps(dict(type='meta',base=sorted(base),threshold=str(threshold))),flush=True)
 for u in orbits(base):scan_one(u)
