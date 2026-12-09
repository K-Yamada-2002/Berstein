"""Combine checked nonempty bins and the certified interval already on main."""
import json,sys
from pathlib import Path
from fractions import Fraction as Q

d=Path(sys.argv[1])
spec=Path(__file__).with_name('windows.tsv')
U=10**15
n=90000
start=Q('4.1')
old_upper=Q('4.373473241262009')  # Rational upper bracket of g from the B19 proof.
last=start
tab=[]
for line in spec.read_text().splitlines():
 j,sa,sb=line.split()
 assert j==f'{len(tab):02d}'
 x,y=map(Q,(sa,sb))
 assert x==last and x<y
 step=Q(-(-(y-x)*U//n),U)
 f=json.loads((d/(j+'.audit')).read_text())
 assert f['scan']==[sa,sb] and f['netsize']==f['gridbins']==n
 assert -(-(y-x)//step)==n
 assert Q(f['largest_possible_disjoint_subinterval_upper'])<=2*step
 tab.append((x,y,step))
 last=y
assert len(tab)==64 and last==Q('4.373473241262008')<old_upper
# All adjacent bins yield a witness spacing < s_1+s_2. For the seam to g
# use the last bin width plus a rational upper bound on the residual.
upper=max(max(2*t for _,_,t in tab),tab[-1][2]+old_upper-last)
assert upper<Q('0.000000095')
print(json.dumps(dict(total=64*n,mesh_windows=len(tab),rational_generation_range=[str(start),str(last)],
 gap_bound=str(upper),rounded_gap_bound='0.000000095',target=['4.1','4.52'])))
