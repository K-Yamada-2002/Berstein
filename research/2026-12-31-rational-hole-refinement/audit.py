from fractions import Fraction as F
from pathlib import Path
from verify import side
import json
def load(name,t,N=4):
 rows=json.loads(Path(name).read_text())
 from math import gcd
 wanted=[(1,F(0),F(0))]+[(q,F(a,q),F(a,q)) for q in range(2,N) for a in range(1,q//2+1) if gcd(a,q)==1 and F(a,q)>F(21,100)]
 wanted += [(N,F(i,1000),F(i+1,1000)) for i in range(210,500)]
 assert [(x[0],F(x[1]),F(x[2])) for x in rows]==wanted
 cols=[]
 for q,ll,hh,a,b in rows:
  l,h=F(ll),F(hh)
  cols.append([(q,l,h,side(q,l,h,1,a,t)),(q,1-h,1-l,side(q,1-h,1-l,-1 if q==1 else 1,b,t))])
 return cols
def assert_bounds(cols,extra):
 # Controls used both in this proof and in the earlier author width proof.
 D=max(x[3] for r in cols for x in r); W=max(sum(x[3] for x in r) for r in cols)
 assert D<F(265,1000) and W<F(491,1000)
 assert max(x[3] for r in cols[1:] for x in r)<F(251,1000)
 assert max(sum(x[3] for x in r) for r in cols[1:])<F(489,1000)
 assert cols[0][1][3]<F(226,1000)
 # Parent convergence bound at r in (0.5,0.79]
 assert F(265,1000)+F(756,1000)/4<F(1,2)
 for r in (F(1,2),F(79,100)):
  assert r>F(251,1000)+F(756,1000)*r*r
 for r in (F(1,2),F(1)):
  assert 2*r>F(265,1000)+F(756,1000)*r*r
 def mins(f,z):
  return min(f*min(s-e*s*s for s in (3+l,3+h+z)) for r in cols for q,l,h,e in r)
 # k=2 direct and k<=2 with nonempty z. Use arbitrary z <=5/6, s>=2.
 assert min(min(s-e*s*s for s in (2+l,2+h)) for r in cols for q,l,h,e in r)>F(756,1000)
 M=F(756,1000)/4
 for s,DB in ((2,F(251,1000)),(2+F(79,100)+F(5,6),F(251,1000)), (2,F(265,1000)),(2+F(5,6),F(265,1000)), (2,F(226,1000)),(3+F(5,6),F(226,1000))):
  assert s-DB*s*s>M
 # Since k=3 already implies b,Q >=3, B+W < .740.
 assert mins(9,F(1,3))>F(740,1000)
 assert mins(64,F(2,5))>F(740,1000)
 assert mins(1,F(0))>F(251,1000)+F(489,4000)
 if extra:
  assert mins(1,F(0))>F(251,1000)+F(489,1000)/F(15,8)**2
  # Complete tail 22 is 2/5, denom 5; longer tail beginning 22 has d>=12.
  assert mins(25,F(2,5))>F(740,1000)
  assert mins(144,F(3,7))>F(740,1000)
 def fmt(x,up):
  a=x*10**9
  return -(-a.numerator//a.denominator) if up else a.numerator//a.denominator
 print('charts',len(cols),'W max',fmt(W,True),'D max',fmt(D,True),'33 min',fmt(mins(9,F(1,3)),False),'321 min',fmt(mins(64,F(2,5)),False))
 if extra: print('322 terminal min',fmt(mins(25,F(2,5)),False),'322 longer min',fmt(mins(144,F(3,7)),False))
if __name__=='__main__':
 # sqrt bounds, beta lower bounds, 4 digit exclusions independently checked.
 for t,q,b in ((F(108,25),1,F(22,100)),(F(108,25),2,F(228,1000)),(F(113,25),1,F(21,100))):
  assert t*b+(b/q)**2<1
 # hole radii < 1/(2n²): alpha is larger, and compare
 # (1/2)*(t-1/(2n²)) > 1 since t>=4.209.
 assert F(4209,1000)/2-F(1,4)>1
 # at n>=1, any A>=5 violates A²-tA-1/n²<=0
 assert 25-5*F(108,25)-1>0
 # n=1, initial 4: A<4.08, but next digit adds at least 1/5 if not terminal.
 assert F(102,25)**2-F(108,25)*F(102,25)+1>0
 # α_1>1/4.08 follows comparison with positive root; overlap with β_4 > .22/16.
 assert F(25,102)+F(22,1600)>F(1,4)
 # For n>=2, A<4.38, prohibiting nonterminal 4 given theta,z>=1/5.
 assert F(219,50)**2-F(108,25)*F(219,50)-F(1,4)>0
 assert F(228,1000)+F(22,100)*F(228,1000)**2>F(4,17)
 assert_bounds(load('barriers-4209.json',F(4209,1000),32),False)
 assert_bounds(load('barriers.json',F(528,125)),False)
 assert_bounds(load('barriers-4250.json',F(17,4)),True)
