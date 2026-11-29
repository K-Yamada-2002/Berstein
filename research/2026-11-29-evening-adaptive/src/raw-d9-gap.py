import importlib.util,sys
from pathlib import Path
from fractions import Fraction as Q
from bisect import bisect_right
p=Path(__file__).with_name('raw-316-cover-dyadic.py')
s=importlib.util.spec_from_file_location('m',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
z=Q('4.128222908939')-3;n=int(sys.argv[1]) if len(sys.argv)>1 else 9
P,R0=(sys.argv[2] if len(sys.argv)>2 else '1221122/221333').split('/'); A=sorted(m.child(w) for w in m.extend([P],n));R=sorted(m.child(w) for w in m.extend([R0],n))
rl=[l[0] for l,h,w in R]; rh=[h[1] for l,h,w in R]
assert all(x<y for x,y in zip(rh,rh[1:]))
left=Q(0);right=Q(2);cross=[]
for l,h,w in A:
 i=bisect_right(rl,z-l[0])-1
 if i>=0:
  if h[1]+rh[i]>=z:cross.append((float(l[0]+rl[i]+3),float(h[1]+rh[i]+3),w,R[i][2]))
  else:left=max(left,h[1]+rh[i])
 if i+1<len(rl):right=min(right,l[0]+rl[i+1])
print(len(A),len(R),'cross',cross[:10],len(cross),'outer bounds',float(left+3),float(right+3),'diff',float(right-left))
if not cross:print(f'certified raw gap: ({left+3}, {right+3})')
