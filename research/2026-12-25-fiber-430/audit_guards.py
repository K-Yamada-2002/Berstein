#!/usr/bin/env python3
"""Independent rational CF matrix guard audit. Necessary words are
validated individually, inner guard via equal-radius finite tree + fixed
stem centres. No imports from discovery language or graph checkers."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
J=F(5,19),F(19,24)
FREE=F(1,4),F(4,5)
def mat(w):
 a,b,c,d=1,0,0,1
 for x in w:
  k=int(x);a,b,c,d=b,a+k*b,d,c+k*d
 return a,b,c,d
def hull(w,J=J):
 a,b,c,d=mat(w)
 z=[(a*q+b)/(c*q+d)for q in J]
 return min(z),max(z)
def legal(w,bans):
 return not any(b in w for b in bans)
def hbounds(w,i,outer=J):
 A=hull(w[:i][::-1],outer);B=hull(w[i+1:],outer)
 return int(w[i])+A[0]+B[0],int(w[i])+A[1]+B[1]
def audit(root):
 # All classical digits beyond three excluded below 4.4 by Perron
 # and unrestricted positive-tail bound for digits <=4.
 t=F(43,10)
 assert 4+2*F(1,5)>t>2+2*J[1]
 assert all(J[0]<=hull(d)[0]<hull(d)[1]<=J[1]for d in '123')
 assert hull('3')[1]<hull('2')[0]<hull('2')[1]<hull('1')[0]
 r=json.loads((root/'necessary.json').read_text())
 B=set((root/'necessary.bans').read_text().split())
 assert B=={w for w,_,_ in r['ban']}=={w[::-1]for w in B}
 low=[]
 for w,i,a in r['ban']:
  assert w[i]=='3'
  l,_=hbounds(w,i,FREE)
  assert l==F(a)>t
  low.append(l)
 # Any legal radius-eight window about a central 3 has height < cap.
 cap=F('4.29999')
 C=set((root/'inner.bans').read_text().split())
 assert C=={w[::-1]for w in C}
 radius=8
 stack=[('','')];nodes=pruned=accepted=0;top=F(0);maxlen=0
 while stack:
  x,y=stack.pop();nodes+=1
  w=x[::-1]+'3'+y
  if not legal(w,C):pruned+=1;continue
  _,h=hbounds(w,len(x))
  if h<cap:
   accepted+=1;top=max(top,h);maxlen=max(maxlen,len(w));continue
  assert len(x)+len(y)<2*radius,(x,y,h)
  left=len(x)<len(y)
  stack += [(x+d,y)if left else(x,y+d)for d in '123']
 # Both stems fix all local rivals whose radius-eight window can see
 # the mark. For every such 3 compute direct bound with both stems.
 u='11213222112221122211222112'
 v='12111111122211222112221122211'
 assert min(len(u),len(v))>=radius and legal(u,C) and legal(v,C)
 w=u[::-1]+'3'+v;k=len(u);near=[]
 for i in range(k-radius,k+radius+1):
  if i!=k and w[i]=='3':
   _,h=hbounds(w,i)
   assert h<cap
   near.append([i-k,str(h)])
 # Simple S lower graph stems 1/1: no adjacent 3, and every radius-one
 # window about any other 3 belongs to avoid-131 language.
 small=max(3+hull(a)[1]+hull(b)[1]for a in '123'for b in '123'if a+'3'+b!='131')
 assert small<t
 gamma=min(hull(str(i))[0]-hull(str(i+1))[1]for i in (1,2))
 assert gamma>0
 return dict(necessary=len(B),least_rival_lower=str(min(low)),inner=len(C),cap=str(cap),bulk_nodes=nodes,bulk_pruned=pruned,bulk_accepted=accepted,max_upper=str(top),max_tested_length=maxlen,stems=[u,v],near=near,oneban_upper=str(small),digit_cylinder_gap=str(gamma))

if __name__=='__main__':
 print(json.dumps(audit(Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).resolve().parent),indent=2))
