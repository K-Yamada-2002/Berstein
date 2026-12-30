from new_annulus import *
from fractions import Fraction as F
rt=('1','2')
x=t.sweep(t.inward('-.281872'),t.inward('-.0411'),t.inward('.0005'),2_000_000,True,False,root=rt)
for k,l,h in x['low'][:2]:
 for scale in ('1e-6','1e-8','1e-10','1e-12','1e-16','1e-20'):
  sc=t.inward(scale); r=t.sweep(l,h,sc,1_000_000,True,False,root=rt); top=r['low'][0];_,l,h=top
  m=(l+h)//2
  print(scale,top[0], str(F(m,t.S)),[(w,z) for _,_,w,z in t.boxes(m,m,sc,1_000_000,True,False,root=rt)])
