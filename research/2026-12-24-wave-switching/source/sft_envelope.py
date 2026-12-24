"""Exact caps for finite-memory envelopes of the switching language.
Symmetric envelope keeps only absent words whose reverse is also absent;
it contains both the switching language and its reversal.
"""
import json
from fractions import Fraction as F
from pathlib import Path
from switch_graph import build,L,alphabet,target,cap,Language
from finite_type import min_absent,suffix_graph,compare
from collections import defaultdict
def reverse(G):
 R={v:defaultdict(set)for v in G}
 for v,g in G.items():
  for a,S in g.items():
   for u in S:R[u][a].add(v)
 return {v:{a:frozenset(S)for a,S in g.items()}for v,g in R.items()}
def main():
 G,_=build(2)
 for n,bans,counts in min_absent(G,12):
  if n<7:continue
  for sym in (False,True):
   words=bans if not sym else [w for w in bans if w[::-1] in set(bans)]
   H=suffix_graph(Language(alphabet,words));l,h,e,w=cap(H,reverse(H))
   rec=dict(n=n,symmetric=sym,bans=[''.join(map(str,w))for w in words],states=len(H),edges=e,lower=str(l),upper=str(h),lower_dec=float(l),upper_dec=float(h),safe=h<target,unsafe=l>target,extremal=w)
   print(json.dumps(rec),flush=True)
   if rec['safe']:
    Path(__file__).with_name('safe-envelope-'+str(n)+('-sym'if sym else '')+'.json').write_text(json.dumps(rec,indent=2))
if __name__=='__main__':main()
