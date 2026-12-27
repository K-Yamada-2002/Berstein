"""Exact outward refinement of the one direct-safe leaf obstruction.
No global flag removal: this tests the actual old hand and selected local
shape/ratio/residual box. All interval arithmetic uses rational Fractions.
"""
from pathlib import Path
from fractions import Fraction as F
import json
ls=Path('rank10/state/chart').read_text().splitlines()
N,W,D,T,Q=map(int,ls[0].split());S=16;assert (N,W,D,T,Q)==(42,419,208,64,1<<40)
st=[list(map(int,l.split()))for l in ls[1:N+1]]
cut=[F(x,Q)for x in map(int,ls[N+1].split())]
assert len(cut)==W*T+1
def shape(i,a,b):
 l,h=st[i][3:5];return tuple(F(l+(h-l)*k//S,Q)for k in (a,b))
def hull(i):
 return tuple(F(x,Q)for x in st[i][5:9])
def follow(i,w):
 for x in w:
  i=st[i][int(x)-1];assert i>=0
 return i
def cf(w,x):
 for d in w[::-1]:x=1/(int(d)+x)
 return x
def norm(t,m,M,r):return (t-m)*(1+r*M)/((M-m)*(1+r*t))
def coord(state,w,terminal,ranges,endpoint=None):
 m,Mlo,Mhi,H=hull(state) # m low/high; M low/high
 # Rename carefully: m=lower extremum lower, Mlo=lower extremum upper,
 # Mhi=upper extremum lower, H=upper extremum upper.
 hb=hull(terminal)
 raw=(hb[0],hb[3]) if endpoint is None else (hb[0:2] if endpoint==0 else hb[2:4])
 t=sorted(cf(w,x)for x in raw)
 l=norm(t[0],Mlo,H,ranges[0]);h=norm(t[1],m,Mhi,ranges[1])
 return max(F(0),l),min(F(1),h)
def interval_minmax(values):
 values=list(values);return min(values),max(values)
rx=shape(22,2,3);ry=shape(3,0,1);lam=(cut[W*T-6208],cut[W*T-6207])
assert follow(22,'2')==17
# F_2 decreases, so its minimum comes from the terminal maximum.
left=coord(22,'2',17,rx,1);right=coord(22,'2',17,rx,0)
w=(right[0]-left[1],right[1]-left[0]);assert w[0]>0
childrow=120479;bin_no=childrow%W;assert childrow//W==2*(3*N+17)+1
actual_ratio=(w[0]/lam[1],w[1]/lam[0])
child_ratio=(max(actual_ratio[0],cut[bin_no*T]),min(actual_ratio[1],cut[(bin_no+1)*T]));assert child_ratio[0]<=child_ratio[1]
p=(F(49831961136242,D*Q),F(49832004302591,D*Q))
# Inward donor affine map. For actual v, p=(l+(w+lambda)*v)/(1+lambda).
# Bound inverse using all rectangular corners; numerator positive and each
# fixed-input function is fractional linear in lambda, hence endpoints.
v=interval_minmax((P*(1+x)-l)/(t+x)for P in p for x in lam for l in left for t in w)
v=(max(v[0],F(31,D)),min(v[1],F(32,D)));assert v[0]<v[1]
# Child state 17 is the short arm, reflected because parity is 1.
rs=(1/(2+rx[1]),1/(2+rx[0]));rl=ry
word='1131211231';end=follow(17,word)
forced=coord(17,word,end,rs);reflected=(1-forced[1],1-forced[0])
other=interval_minmax((1+x)*z-x*y for x in child_ratio for z in v for y in reflected)
other=(max(F(0),other[0]),min(F(1),other[1]))
def intersects(a,b):return a[0]<=b[1] and b[0]<=a[1]
front=[('',3)];steps=[]
for d in range(1,15):
 nxt=[]
 for w0,i in front:
  for j,t in enumerate(st[i][:3],1):
   if t<0:continue
   w1=w0+str(j);h=coord(3,w1,t,rl)
   if intersects(h,other):nxt.append((w1,t))
 steps.append({'depth':d,'survivors':len(nxt),'prefixes':[w for w,_ in nxt][:20]})
 front=nxt
 if not front:break
 if len(front)>100000:break
def pair(x):return [str(z)for z in x]
res={'row':777148,'rank':1,'parent_shape':list(map(pair,(rx,ry))),'parent_ratio':pair(lam),'parent_residual':pair(p),'old_donor_row':childrow,'child_atom':31,'left_image_endpoints':[pair(left),pair(right)],'left_width':pair(w),'child_ratio':pair(child_ratio),'child_value':pair(v),'forced_state':17,'forced_word':word,'forced_coord':pair(forced),'other_needed':pair(other),'other_needed_decimal':[float(z)for z in other],'depth_counts':steps,'excluded':not front,'scope':'outer landing compatibility on one leaf only'}
print(json.dumps(res,indent=2))
