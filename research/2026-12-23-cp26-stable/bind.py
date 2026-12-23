from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'2026-12-20-width'))
from chart import Chart
from verify import Binding
bans=tuple('11131112 11131113 1312 1313 21113111 2131 31113111 3131'.split())
c=Chart(bans,120,96,'2.42',memory=2,group='23+12')
b=Binding(c,['0 96']*(2*c.n*c.n*c.width))
x,y=b.side('11112'),b.side('11121')
if x[4][0]<y[4][0]:x,y=y,x
i,p,m,M,u=x;j,q,a,A,t=y
idx,k,r=b.cell(i,p,j,q,t[0]/u[1],t[1]/u[0])
assert (idx,k)==(102599,-1)
l,h=(96-52,96-51) if p else(51,52)
low=3+((96-l)*(m[1]+a[1])+l*(M[1]+A[1]))/96
high=3+((96-h)*(m[0]+a[0])+h*(M[0]+A[0]))/96
assert F('4.24603820574158')<low<high<F('4.24608253284470')
print(idx,k,low,high)
