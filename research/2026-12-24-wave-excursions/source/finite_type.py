"""Strict language inclusion and finite-type test for the K=2 switching graph.

Words of a bi-extendable finite labeled graph are exactly finite paths
from its complete recurrent state set. Nonempty successor subsets decide
word occurrence. Product-subset BFS proves language inclusion or returns
a shortest separating word. Minimal absent words up to length n supply
a candidate SFT, then equivalence is checked for *all* word lengths.
"""
import json,sys,os
from collections import deque
from pathlib import Path
from functools import lru_cache
from switch_graph import build,L,alphabet,digits
def suffix_graph(L):
 G={s:{a:frozenset([q])for a,q in L.transitions[s].items()if q is not None} for s in L.states}
 return trim(G)
def trim(G):
 V=set(G)
 while True:
  inc=set();out=set()
  for s in V:
   for a,S in G[s].items():
    ok=S&V
    if ok:inc|=ok;out.add(s)
  nxt=inc&out
  if nxt==V:break
  V=nxt
 return {s:{a:S&V for a,S in G[s].items()if S&V}for s in V}
def step(G,S,a):return frozenset(t for s in S for t in G[s].get(a,()))
def word_states(G,w):
 S=frozenset(G)
 for a in w:
  S=step(G,S,a)
  if not S:break
 return S
def compare(G,H):
 # Is every word of G also a word of H?
 initial=(frozenset(G),frozenset(H));q=deque([(initial,())]);seen={initial}
 while q:
  (u,v),w=q.popleft()
  for a in alphabet:
   U=step(G,u,a)
   if not U:continue
   V=step(H,v,a)
   if not V:return False,w+(a,),len(seen)
   z=(U,V)
   if z not in seen:seen.add(z);q.append((z,w+(a,)))
 return True,(),len(seen)
def strict_union(G,A,B):
 initial=(frozenset(G),frozenset(A),frozenset(B));q=deque([(initial,())]);seen={initial}
 while q:
  (g,a,b),w=q.popleft()
  for x in alphabet:
   Gg=step(G,g,x)
   if not Gg:continue
   Aa=step(A,a,x);Bb=step(B,b,x);z=(Gg,Aa,Bb)
   if not Aa and not Bb:return w+(x,),len(seen)
   if z not in seen:seen.add(z);q.append((z,w+(x,)))
 return None,len(seen)
def min_absent(G,maxlen):
 # Track suffix automata simultaneously: w and w with its first digit removed.
 # A minimal absent word x has both maximal proper factors allowed.
 initial=frozenset(G);active=[((),initial,initial)];bans=[];counts=[]
 for n in range(1,maxlen+1):
  nxt=[];add=[]
  for w,S,T in active:
   for a in alphabet:
    U=step(G,S,a);V=step(G,T,a)if w else initial
    if U:nxt.append((w+(a,),U,V))
    elif V:add.append(w+(a,))
  bans.extend(add);counts.append((n,len(nxt),len(add)))
  yield n,list(bans),list(counts)
  active=nxt
def main(maxlen=12):
 G,_=build(2);A=suffix_graph(L[0]);B=suffix_graph(L[1])
 result=dict(A_in_switch=compare(A,G),B_in_switch=compare(B,G),strict_union=strict_union(G,A,B))
 print(json.dumps(dict(containment=result)),flush=True)
 from switch_graph import Language
 for n,bans,counts in min_absent(G,maxlen):
  if n<5:continue
  H=suffix_graph(Language(alphabet,bans))
  eq,w,states=compare(H,G) # G ⊆ SFT follows from forbidden word construction.
  print(json.dumps(dict(n=n,bans=len(bans),words=counts[-1][1],new_bans=[''.join(map(str,w))for w in bans if len(w)==n],equal=eq,counterexample=''.join(map(str,w)),product_states=states)),flush=True)
  if eq:
   Path(__file__).with_name('finite-bans.json').write_text(json.dumps([''.join(map(str,w))for w in bans],indent=2))
   break
if __name__=='__main__':main(int(sys.argv[1])if len(sys.argv)>1 else 12)
