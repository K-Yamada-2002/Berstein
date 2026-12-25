"""Which fixed entrances can plausibly cover the whole new annulus?"""
from new_annulus import *
from itertools import product
from fractions import Fraction as F
q0,q1=F(NEW[0],S),F(NEW[1],S)
pe=F(382,1000); low,high=F(191,1000),F(416,1000)
assert min(low-q1*high*pe,q0*low-high*pe)>F(6,1000)
assert (1+q1)*high*pe**7<F(229,100000)

def candidates(j):
    L,U=bands()[j]
    for k in range(2 if j==0 else 1,7,2):
        for a,b in product('123',repeat=2):
            if a==b=='1':continue
            w,z='1'*k+a,'1'*k+b
            if t.context(w) is None or t.context(z) is None: continue
            bad=[]
            for i in range(32):
                x=L+(U-L)*i//32;y=L+(U-L)*(i+1)//32
                bs=t.boxes(x,y,0,15000,False,True,root=(w,z),max_depth=35)
                if next(bs,None) is None:bad.append(i)
            yield dict(sign=j,tag=f'{k}/{a}{b}',excluded=len(bad),example=bad[:1])
if __name__=='__main__':
    for j in range(2):
        for r in candidates(j):print(json.dumps(r))
