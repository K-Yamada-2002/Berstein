from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json,re
from audit import mat,text
roots=json.load(open('scale-geometry.json'))
def graph(p):
 with open(p)as f:
  n,Q=map(int,next(f).split());states={}
  for i in range(n):
   name,a,b,c,d,m=next(f).split();states[name.split('_')[1]]=[F(int(x),Q)for x in (a,b,c,d)]
   for _ in range(int(m)): next(f)
 return n,states
runs=[('binary-k2-m2.graph','macro-binary-k2-m2.mask','macro2.log','macro2.time'),('binary-k2-m4.graph','macro-binary-k2-m4.mask','macro4.log','macro4.time'),('binary-k3-m4.graph','macro-binary-k3-m4.mask','macro-k3m4.log','macro-k3m4.time'),('binary-k4-m3.graph','macro-binary-k4-m3.mask','macro-k4m3.log','macro-k4m3.time')]
out=[]
for gr,mask,log,time in runs:
 n,S=graph(gr);raw=Path(mask).read_bytes();header,arr=raw.split(b'\n',1)
 k,q,z,r=header.decode().split();assert int(k)==n and len(arr)==n*n*int(q)*int(z)*2 and not any(arr)
 m=re.search(r'-k(\d+)-m(\d+)',gr);K,M=map(int,m.groups())
 bound=[]
 for root in roots:
  us=root['common'];wd=[];sh=[]
  for u in us:
   a,b,c,d=mat(u);shape=F(c,d);l,h,p,q1=S[u[-K:]]
   assert p<=shape<=q1
   x,y=sorted((a*t+b)/(c*t+d)for t in (l,h));wd.append(y-x);sh.append(str(shape))
  ratio=wd[0]/sum(wd);assert F(r)<ratio<1-F(r)
  bound.append(dict(radius=root['radius'],shape=sh,q=text(ratio)))
 history=[]
 for line in Path(log).read_text().splitlines():
  m=re.match(r'\d+ remain (\d+) drop (\d+)',line)
  if m:history.append(int(m[1]))
 assert history[-1]==0
 out.append(dict(graph=gr,mask_header=header.decode(),bytes=len(arr),sha256=sha256(raw).hexdigest(),states=n,macro=M,rounds=len(history),survival=history,physical_roots=bound,time=Path(time).read_text().strip()))
print(json.dumps(out,indent=2))
