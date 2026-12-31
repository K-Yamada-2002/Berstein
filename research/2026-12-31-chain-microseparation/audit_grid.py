"""Independent explicit-witness replay, no search code imported."""
from audit import *
from collections import Counter
from os.path import commonprefix
import sys
rows=[json.loads(x)for x in open(sys.argv[1])]
N=len(rows);l=F('4.126042578828871934106');h=F('4.126042578828871934268')
assert N==1024
p,t3=bounds();assert l<p[0]<p[1]<t3[0]<t3[1]<h
radii=Counter();markers=Counter();arm_groups={};points=[];maxother=F(0)
for j,r in enumerate(rows):
 a=l+(h-l)*j/N;b=l+(h-l)*(j+1)/N
 assert j==r['j']
 if 'window' in r:assert [str(a),str(b)]==r['window'] and r['found']
 u,v=r['left'],r['right'];w=u[::-1]+'3'+v
 radius=max([0]+[i+1 for a1 in (u,v)for i,d in enumerate(a1)if d=='3'])
 assert radius==r['r'] and radius<=6
 low,high=interval(u,TW);vlow,vhigh=interval(v,TW)
 low,high=3+low+vlow,3+high+vhigh
 assert a<low<high<b
 # Validate all-2 padded witness, including the actual three-digit sites.
 for i,d in enumerate(w):
  if d!='3' or i==len(u):continue
  x=3+interval(w[:i][::-1],TW)[1]+interval(w[i+1:],TW)[1]
  assert x<low;maxother=max(maxother,x)
 assert all(p not in w for p in ('3132','2313'))
 points.append((low,high));radii[radius]+=1;markers[(u[:radius],v[:radius])]+=1
 arm_groups.setdefault(radius,([],[]));arm_groups[radius][0].append(u);arm_groups[radius][1].append(v)
gaps=[points[0][1]-l,h-points[-1][0]]+[b[1]-a[0]for a,b in zip(points,points[1:])]
gap=max(gaps);assert gap< F(3165,10**25) # 3.165e-22
guardgroups=[]
for r,(aa,bb) in arm_groups.items():
 u,v=commonprefix(aa),commonprefix(bb);w=u[::-1]+'3'+v
 H=max(3+interval(w[:i][::-1])[1]+interval(w[i+1:])[1]for i,d in enumerate(w)if d=='3'and i!=len(u))
 assert H<l
 guardgroups.append(dict(radius=r,left=u,right=v,all_binary_tails_noncentral_upper=text(H),witnesses=len(aa)))
print(json.dumps(dict(witnesses=N,by_radius=dict(radii),markers=[dict(left=a,right=b,count=n)for (a,b),n in markers.items()],span=[str(l),str(h)],universal_grid_spacing=str((h-l)/N),max_actual_consecutive_gap_upper=text(gap),max_noncentral_upper=text(maxother),common_prefix_groups=guardgroups),indent=2))
