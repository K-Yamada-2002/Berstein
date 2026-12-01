from pathlib import Path
import numpy as np,json,sys,re
from lookup import read
C,L,H,B,G,X=read('../mid2/candidate');D,a,b,R,Q,Y=read('candidate')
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
p=Path('../mid2-d5/matchup-d4.log')
q=Path('../mid2-d5/matchup-d5.log')
d4=sorted(map(int,re.findall(r'^lost (\d+)$',p.read_text(),re.M)))
d5=sorted(map(int,re.findall(r'^lost (\d+)$',q.read_text(),re.M)))
assert d4==d5 and len(d4)==80
rng=np.random.default_rng(411)
scope=sorted(map(int,rng.choice(d4,24,replace=False)))
sample2=np.zeros_like(new);back={}
for n in scope:
 g,bt=divmod(n,W*T); k,t=divmod(bt,T); i,j=divmod(g,M)
 for u in [p for p,t0 in enumerate(idx)if t0==i]:
  for v in [p for p,t0 in enumerate(idx)if t0==j]:
   sample2[u,v,k,t]=1;back[((u*N+v)*W+k)*T+t]=int(n)
sample2.tofile('sample.bin')
Path('sample.json').write_text(json.dumps(dict(refined=N,projections=idx,strict_shapes=proper,parents=scope,back=back),indent=2)+'\n')
