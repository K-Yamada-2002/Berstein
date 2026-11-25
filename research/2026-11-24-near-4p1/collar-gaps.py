"""Prove a uniform matching-collar window for close exact-witness splices."""
import json,importlib.util
from fractions import Fraction as F
spec=importlib.util.spec_from_file_location('vf','verify-fiber.py')
vf=importlib.util.module_from_spec(spec);spec.loader.exec_module(vf)
q=F(41,10)
G=vf.chart(json.load(open('necessary-complete.json')))
todo=[(0,'','')];ny=nn=0;cols=[set(),set()]
while todo:
 i,l,r=todo.pop()
 if min(len(l),len(r))>=14:
  a,b=l[:14],r[:14]
  w=a[::-1]+'3'+b
  highs=[];lows=[]
  for c in range(7,22):
   if c!=14 and w[c]=='3':
    x,y=w[c-7:c][::-1],w[c+1:c+8]
    highs.append(3+vf.edge_extreme(x,False)+vf.edge_extreme(y,False))
    lows.append(3+vf.edge_extreme(x,True)+vf.edge_extreme(y,True))
  if max(lows,default=0)>q:nn+=1
  else:
   assert max(highs,default=0)<F('4.099131')
   cols[0].add(a);cols[1].add(b);ny+=1
 else:
  todo.extend((j,l+d if s else l,r if s else r+d) for j,d,s in G[i])
assert (ny,nn)==(202,4)
for W in cols:
 C=sorted((vf.edge_extreme(w,True),vf.edge_extreme(w,False),w) for w in W)
 g,u,v=min((b[0]-a[1],a[-1],b[-1]) for a,b in zip(C,C[1:]))
 print(len(W),g,float(g),u,v)
 assert len(W)==168 and g==F(2951875,159903773459498352)>F(18,10**12)
