from pathlib import Path
import numpy as np,json,sys,re
from lookup import read
C,L,H,B,G,X=read('../slim/candidate');D,a,b,R,Q,Y=read('candidate')
assert (L,H,B,G,C['forbidden'],set(C['ext']))==(a,b,R,Q,D['forbidden'],set(D['ext']))
M=len(X);N=len(Y);T=len(B);W=H-L+1
table={tuple(q):i for i,q in enumerate(C['geometry'])}
idx=[table[(c,p,w[-2:])] for c,p,w in D['geometry']]
proper=0
for i,j in enumerate(idx):
 s0,l0,h0=X[j];s1,l1,h1=Y[i]
 # Stationary extremal tails depend on the forbidden context and parity only.
 assert (l0,h0)==(l1,h1)
 assert s0[0]<=s1[0]<=s1[1]<=s0[1]
 proper+=s1!=s0
def mask(p,side):return np.fromfile(p,dtype='u1').reshape(side,side,W,T)
src=sys.argv[1];obj=mask(src,M)
new=np.zeros((N,N,W,T),dtype='u1')
for u,i in enumerate(idx):
 for v,j in enumerate(idx):new[u,v]=obj[i,j]
new.tofile('lift.bin')
# Sample 24 known-failing coarse addresses on the exact same later mask if still active.
# Some are from earlier stages; fixed-vs-refined independent audit handles all statuses afresh.
notes=Path('../slim/alt-batch.fail').read_text().splitlines()[:150]
errors=[]
for line in notes:
 m=re.search(r'geometry=(\d+) bin=(-?\d+) types=([\d,]+)',line)
 if not m:continue
 g,k=map(int,m.groups()[:2]);i,j=divmod(g,M)
 for t in map(int,m[3].strip(',').split(',')):
  if obj[i,j,k-L,t]:errors.append((i,j,k,t))
sample1=np.zeros_like(obj);sample2=np.zeros_like(new)
rng=np.random.default_rng(273)
choose=sorted({errors[i]for i in rng.choice(len(errors),min(30,len(errors)),replace=False)})
for i,j,k,t in choose:
 sample1[i,j,k-L,t]=1
 for u in [u for u in range(N) if idx[u]==i]:
  for v in [v for v in range(N) if idx[v]==j]:
   sample2[u,v,k-L,t]=1
sample1.tofile('sample-coarse.bin');sample2.tofile('sample-refined.bin')
Path('lift.json').write_text(json.dumps(dict(lift=idx,groups=choose,strict=proper,width=W,coarse=M,refined=N,sample_coarse=int(sample1.sum()),sample_refined=int(sample2.sum())),indent=2)+'\n')
print(M,N,proper,len(choose),int(sample2.sum()))
