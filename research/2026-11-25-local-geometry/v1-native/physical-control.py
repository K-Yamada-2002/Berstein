"""Local anchored-window controls for one frozen V1 mask, not post-fixedness."""
import json,subprocess,sys
from fractions import Fraction as F
from math import floor,ceil
from pathlib import Path
def shape(w):
 r=F(0)
 for c in w:r=1/(int(c)+r)
 return r
def scale(a,b):
 U=2**48
 return list(map(str,[floor(a*U),ceil(b*U)]))
f,mask,i,t,which=sys.argv[1:];i,t=int(i),int(t)
m=json.load(open(f+'.json'));r=m['root'][i]
W=r['lower'][0],r['upper'][1]
h=(F('4.1')-F(str(W[0])))/(F(str(W[1]))-F(str(W[0])))
tgt=[F(t-1,32),F(t+1,32)]
if which=='point':
 # 2e-3 wide window around the physical target, using the printed estimate
 # only to nominate rational knots; not an exact root interval claim.
 z=(h*1000).__floor__()
 tgt=F(z,1000),F(z+2,1000)
g,b=r['geom'],r['bins'][0]
p=F(m['pitch'])
E=list(map(F,r['ratio_interval']))
X=[shape(r['l']),shape(r['r'])]
Q=lambda x:scale(x,x)
diag=(E[0]-p**b)/(p**(b+1)-p**b)
print('physical position in ratio bin (approx)',float(diag),'normalized candidate',float(h),'knots',tgt,flush=True)
for j in (0,1):
 cmd=['./physical-window',f+'.dat',mask,str(g),str(b),str(t),*scale(*E),*scale(*tgt),str(j),'0','reserved']
 if j:cmd.extend([*Q(X[0]),*Q(X[1])])
 subprocess.run(cmd,check=True)
