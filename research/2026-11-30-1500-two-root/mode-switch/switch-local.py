import numpy as np,json,sys
from pathlib import Path
o=json.loads(Path('../mixed-wide/candidate.json').read_text());s=json.loads(Path('fixed.json').read_text());t=json.loads(Path('switched.json').read_text())
assert s['geometry']==t['geometry'] and s['ext']==t['ext']
axes={tuple(g):i for i,g in enumerate(s['geometry'])}
n=len(axes); assert n==32
old={}
for i,(st,p,h) in enumerate(o['geometry']):
 m=int(i>=16);old[i]=axes[m,h,p]
A=np.fromfile('../mixed-wide/focus.last.bin',dtype=np.uint8).reshape(32,32,381,32)
B=np.zeros_like(A)
for i in range(16):
 for j in range(16,32):
  for a,b in [(0,1),(1,0),(0,0),(1,1)]:
   _,h,p=s['geometry'][old[i]]; x=axes[a,h,p]
   _,h,p=s['geometry'][old[j]]; y=axes[b,h,p]
   B[x,y]=A[i,j]
B.tofile('cloned.bin')
rows=json.loads(Path('../mixed-wide/focus-2.chain.json').read_text())['chain']
N=np.zeros_like(B)
for row in rows:
 _,_,p,q,g,k,t,idx,last=row; i,j=divmod(g,32)
 a,b=old[i],old[j]
 # Window probes, not claims of actual grafts under new shape bounds.
 N[a,b,k+190]=B[a,b,k+190]
 print(json.dumps(dict(g=32*a+b,old_g=g,k=k,requested=[t,last],probed=int(N[a,b,k+190].sum()),old_prefixes=[p,q])))
N.tofile('probe.bin')
