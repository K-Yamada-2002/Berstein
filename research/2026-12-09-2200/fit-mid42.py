import importlib.util
from itertools import combinations
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import json
s=importlib.util.spec_from_file_location('marked',Path(__file__).with_name('marked-exact-envelope.py'))
g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
limit=F('4.1999')
roots=[('13312',f'233{u}') for u in ('31','32','33','21','22','23')]
def observation(w):
 for i,d in enumerate(w):
  if d!='3':continue
  x,y=(w[:i][::-1]+'2'*10,w[i+1:]+'2'*10)
  if x.startswith('233'):x,y=y,x
  if x.startswith('13312')and y[:5] in [t[1]for t in roots]:
   return x,y
witnesses=[p for line in open('netout/4.1999.tsv')if (p:=observation(line.split()[1]))]
bank=['11','13','31','33','121','123','131','132','213','231','313','321','323','331','133','233','332','212','232','333','113','311','312','211','112']
# Only cuts actually preserving the candidate root can participate.
for root in roots:
 points=[(a,b)for a,b in witnesses if a.startswith(root[0])and b.startswith(root[1])]
 mask={}
 for w in bank:
  if any(w in u for u in root):continue
  mask[w]=sum(1<<i for i,(a,b) in enumerate(points)if w in a or w in b)
 res=[]
 for i in (2,3):
  for B in combinations(mask,i):
   if any(v!=w and v in w for v in B for w in B):continue
   x=0
   for w in B:x|=mask[w]
   live=len(points)-x.bit_count()
   if live<min(20,len(points)//4):continue
   try:r=g.endpoints(g.graph(B,*root),28)
   except (AssertionError,ValueError):continue
   if F(r['upper'])>=limit:continue
   res.append((live,float(F(r['upper'])),B,r['states']))
 print(json.dumps(dict(root=root,points=len(points),safe_options=len(res),best=sorted(res,reverse=True)[:15])),flush=True)
