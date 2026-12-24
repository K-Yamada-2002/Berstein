"""Safe excursion NFA: add a synchronized hub-to-hub finite path to
an existing safe SFT. All bi-infinite central heights are bounded exactly.
"""
import json,sys
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from switch_graph import Language,alphabet,cap
from finite_type import suffix_graph,compare,word_states
from sft_envelope import reverse
here=Path(__file__).resolve().parent;base=json.loads((here/'safe-envelope-9-sym.json').read_text())['bans']
L=Language(alphabet,[tuple(map(int,w))for w in base]);G0=suffix_graph(L)
# The full all-two orbit is in G0. For any K>=8, suffix state equals hub.
hub=L.scan((2,)*12);assert hub in G0 and G0[hub][2]==frozenset([hub])
threshold=F('4.3117')
def enlarge(words):
 G={v:{a:set(S)for a,S in E.items()}for v,E in G0.items()}
 for k,w in enumerate(words):
  v=hub
  for i,d in enumerate(map(int,w)):
   u=hub if i==len(w)-1 else ('bridge',k,i)
   if u not in G:G[u]={}
   G[v].setdefault(d,set()).add(u);v=u
 return {v:{a:frozenset(S)for a,S in E.items()}for v,E in G.items()}
def test(words):
 G=enlarge(words);l,h,e,w=cap(G,reverse(G));return dict(words=words,states=len(G),edges=e,lower=str(l),upper=str(h),cap=float(h),safe=h<threshold,extremal=w)
def main():
 found=[];seen=set()
 for k in (2,3,4,5):
  for b in base:
   for x,y in (('', ''),('1',''),('','1'),('3',''),('','3'),('1','1'),('1','3'),('3','1'),('3','3')):
    w='2'*k+x+b+y+'2'*k
    # Assert the newly added path really permits a previously forbidden word.
    if w in seen:continue
    seen.add(w)
    if any(w[i:i+4]in ('1313','3131')for i in range(len(w)-3)):continue
    words=sorted({w,w[::-1]})
    z=test(words);print(json.dumps(dict(k=k,ban=b,**z)),flush=True)
    if z['safe']:found.append(z)
  # Keep a small pilot and stop earlier if results are substantial.
  if len(found)>=12:break
 # Try adding compatible safe excursions together, ordered by cap then total length.
 accepted=[]
 for z in sorted(found,key=lambda z:(z['cap'],sum(map(len,z['words'])))):
  words=sorted(set(accepted+z['words']))
  if len(words)==len(accepted):continue
  a=test(words)
  if a['safe']:accepted=words;print(json.dumps(dict(greedy=True,**a)),flush=True)
  if len(accepted)>=20:break
 (here/'excursions-accepted.json').write_text(json.dumps(accepted,indent=2))
if __name__=='__main__':main()
