from pathlib import Path
import numpy as np
N=32;L=-190;H=190;T=32
s=np.fromfile('../mode/seed.bin',dtype=np.uint8).reshape(N*N,H-L+1,T)
c=np.fromfile('cloned.bin',dtype=np.uint8).reshape(s.shape)
a=np.zeros_like(s); b=np.zeros_like(s)
assert c[217,-160-L,26]; b[217,-160-L,26]=1
rng=np.random.default_rng(3041)
for g in rng.choice(N*N,42,replace=False):
 klist=[i for i,v in enumerate(s[g]) if v.sum()>=4]
 if not klist:continue
 chosen=[klist[int(len(klist)*j)] for j in (.15,.55,.85)]
 for k in set(chosen):
  v=np.flatnonzero(s[g,k])
  for z in {v[0],v[len(v)//2],v[-1]}:a[g,k,z]=1
for g,k in [(81,-11),(243,-11),(217,-160)]:
 a[g,k-L]=s[g,k-L]
a.tofile('sample.bin');b.tofile('probe.bin')
print("controls",int(a.sum()),int(b.sum()))
