import json,sys,numpy as np
from pathlib import Path
from fractions import Fraction as F
U=2**52
stem,a0,b0=sys.argv[1:4];a0,b0=F(a0),F(b0)
a=int(a0*U);b=int(b0*U)
K=8192
# Count cylinders crossing each small numerical bin (counts only choose where to look).
z=np.loadtxt(stem+'.last.tsv',dtype=np.int64,usecols=(2,3))
c=np.zeros(K+1,dtype=np.int64)
i=np.clip((z[:,0]-a)*K//(b-a),0,K-1)
j=np.clip((z[:,1]-a)*K//(b-a),0,K-1)
np.add.at(c,i,1);np.add.at(c,j+1,-1)
c=np.cumsum(c[:-1])
picked=[]
for i in np.argsort(c,kind="stable"):
 if i<5 or i>=K-5 or any(abs(i-u[0])<180 for u in picked):continue
 span=(b0-a0)/K;mid=a0+(int(i)+F(1,2))*span;den=10**14
 lo=round((mid-span/40)*den);hi=round((mid+span/40)*den)
 if hi<=lo:hi=lo+1
 picked.append((int(i),int(c[i]),lo,hi,den))
 if len(picked)>=10:break
Path(stem+'.windows.json').write_text(json.dumps(dict(depth_counts=[int(c.min()),float(np.median(c)),int(c.max())],windows=picked),indent=2)+'\n')
for i,n,a,b,d in picked:print(i,n,a,b,d)
