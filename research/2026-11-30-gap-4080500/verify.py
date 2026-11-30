"""Self-contained exact replay of the rational exclusion and bordering witnesses.

The only spectral input is the Perron symbolic characterization.
"""
from dataclasses import dataclass
from functools import cache
from fractions import Fraction as Q
from itertools import product
import json

LO,HI=map(Q,('4.080500022282568910','4.080500049817431590'))
# If m<=HI<22/5, all digits are <=4 and each tail >=1/5.
# A 4 would already produce >=22/5, so this is exhaustive with 1,2,3.
assert 4<LO<HI<Q(22,5)
J=Q(5,19),Q(19,24)
@cache
def cfbound(w):
 a,b=J
 for d in w[::-1]:
  a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
assert all(J[0]<=cfbound(d)[0]<=cfbound(d)[1]<=J[1] for d in '123')

def candidate(a,b):
 c,d=cfbound(a);e,f=cfbound(b)
 h=min(HI,3+d+f)
 if max(LO,3+c+e)>h:return False
 w=a[::-1]+'3'+b
 return all(3+cfbound(w[:j][::-1])[0]+cfbound(w[j+1:])[0]<=h
            for j,t in enumerate(w) if t=='3' and j!=len(a))
live=[('','')]
counts=[]
for depth in range(1,28):
 live=[(a+x,b+y)for a,b in live for x,y in product('123',repeat=2)if candidate(a+x,b+y)]
 counts.append(len(live))
 if not live:break
assert not live
print(json.dumps(dict(excluded=[str(LO),str(HI)],depth=len(counts),live_counts=counts,spectrum='unrestricted M and L')))

@dataclass(frozen=True)
class R:
 a:Q
 b:Q=Q(0)
 def __add__(self,o):
  return R(self.a+o.a,self.b+o.b)
 def __neg__(self):return R(-self.a,-self.b)
 def __sub__(self,o):return self+-o
 def inv(self):
  n=self.a*self.a-2*self.b*self.b
  assert n
  return R(self.a/n,-self.b/n)
 def sign(self):
  a,b=self.a,self.b
  if not b:return (a>0)-(a<0)
  if not a:return (b>0)-(b<0)
  if a*b>0:return (a>0)-(a<0)
  if a>0:return 1 if a*a>2*b*b else -1
  return 1 if 2*b*b>a*a else -1
 def __lt__(self,o):return (self-o).sign()<0
 def __le__(self,o):return self==o or self<o
def cf(w):
 x=R(Q(-1),Q(1))
 for d in reversed(w):x=(R(Q(int(d)))+x).inv()
 return x

def witness(left,right,lo,hi):
 w=left[::-1]+'3'+right
 heights=[(R(Q(3))+cf(w[:j][::-1])+cf(w[j+1:]),j-len(left))for j,letter in enumerate(w)if letter=='3']
 m,j=max(heights)
 assert j==0 and all(a<m for a,t in heights if t!=0)
 # All 1 or 2 sites, including both tails outside w, are <=2+2(4/5)=18/5.
 assert R(Q(18,5))<m
 assert R(Q(lo))<m<R(Q(hi))
 return dict(outward=[left,right],eventually_constant=2,ball=[lo,hi],coefficients=[str(m.a),str(m.b)],strict_mark=j,checked_other_threes=len(heights)-1)

W1=witness('121133113223111323111323','213213313313331333133312','4.08050002228256889089','4.08050002228256889090')
W2=witness('1211331132113231113231113','2132133133313331333133312','4.08050004981743160729','4.08050004981743160730')
assert Q(W1['ball'][1])<LO<HI<Q(W2['ball'][0])
print(json.dumps(dict(left=W1,right=W2)))
