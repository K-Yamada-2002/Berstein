from fractions import Fraction as Q
from itertools import product
import importlib.util
from pathlib import Path
import json
p=Path(__file__).resolve().parent.parent/'2026-12-13-shared-shapes'
s=importlib.util.spec_from_file_location('t',p/'verify.py')
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
J=(Q(5,19),Q(19,24))
def cf(w,z):
    for a in reversed(w): z=1/(int(a)+z)
    return z
def bounds(w): return sorted(cf(w,x) for x in J)
spec=json.loads((p/'entries.json').read_text())
distinct={}
for rec in spec:
 b=m.BANS[rec['language']]
 legal=lambda w: all(x not in w for x in b)
 rad=m.RADIUS[rec['language']]
 for stem in [*rec['initial'],*(x for grp in rec['supplements'] for x in grp)]:
  distinct[rec['language'],stem]=1
for lang in m.BANS:
 rad=m.RADIUS[lang]; bans=m.BANS[lang]
 tails=[''.join(w) for w in product('123',repeat=rad)]
 actual=max(3+bounds(a)[1]+bounds(b)[1] for a,b in product(tails,repeat=2) if all(w not in a[::-1]+'3'+b for w in bans))
 assert actual==Q(139957,34155) if lang=='five' else actual==Q(165907,39346)
margins=[]
for (lang,st) in distinct:
 l,r=st.split('/')
 for x,y in [(l,r),(r,l)]:
  for j,k in enumerate(y):
   if k!='3': continue
   rad=m.RADIUS[lang]
   ext=[''.join(w) for w in product('123',repeat=rad)]
   exceptional=False
   for e in ext:
    z=y+e
    if any(b in z[i:] for b in m.BANS[lang] for i in range(max(0,len(y)-len(b)+1),len(y)) if z[i:].startswith(b)): continue
    if any(b in e for b in m.BANS[lang]): continue
    word=x[::-1]+'3'+z
    i=len(x)+1+j
    if any(b in word[i-rad:i+rad+1] for b in m.BANS[lang]): exceptional=True
   if not exceptional: continue
   a,b,c,d=1,0,0,1
   for spin in y[:j]:
    digit=int(spin);a,b,c,d=b,a+digit*b,d,c+digit*d
   g=Q(b-c,d)+bounds(x)[0]-bounds(y[j+1:])[1]
   assert g>0
   margins.append(g)
   for u,v in product(bounds(x),bounds(y[j+1:])):
    left=3+u+cf(y[:j]+'3',v)
    right=3+v+cf(y[:j][::-1]+'3',u)
    assert right<left
    assert (left-right)*(b+d*(3+u))==left*(b-c+d*(u-v))
print(len(distinct),len(margins),min(margins))
