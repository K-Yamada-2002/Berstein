# Independent rational audit of the inverse-height enclosure and finite-rank logic.
from fractions import Fraction as F
from itertools import product
n=0
for sl in range(0,4):
 for sh in range(sl,5):
  for el in range(sh+1,8):
   for eh in range(el,9):
    for lo in range(sh,el):
     for hi in range(lo+1,el+1):
      l=F(lo-sh,eh-sh); h=F(hi-sl,el-sl)
      for s,e,z in product([F(sl),F(sh),(F(sl)+sh)/2],[F(el),F(eh),(F(el)+eh)/2],[F(lo),F(hi),(F(lo)+hi)/2]):
       a=(z-s)/(e-s)
       assert 0<=l<=a<=h<=1
       assert 0<=1-h<=1-a<=1-l<=1
       n+=1
Q=1<<40
a=454774703263;b=458857444760;c=775694251982
assert Q*Q-c*(Q+b)==107887581933554939824>0
for L,H in [(a,b),(455285045950,455540217294)]:
 assert (Q+L)**2<2*Q*Q<(Q+H)**2
print("rational inverse enclosures",n,"shape path excluded and both hubs straddle sqrt(2)-1")
