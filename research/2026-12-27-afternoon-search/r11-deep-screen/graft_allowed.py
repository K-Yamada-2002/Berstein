"""Graft only independently accepted fixed-W shape-product captures.
Check all donor/target domains, exact audit record correspondence, no
new demand, and disjoint target ownership. This is not a closure claim.
"""
from pathlib import Path
from collections import defaultdict
import struct,json,sys
H=struct.Struct('<10I');B=struct.Struct('<3I')
seed,out,*pools=sys.argv[1:]
def read(path):
 d=Path(path).read_bytes();h=H.unpack_from(d);assert h[0]==0x48535031
 pos=40;bs=[]
 for i in range(h[-1]):
  start=pos;r,nt,nd=B.unpack_from(d,pos);pos+=12;tr=[];deps=[]
  assert 0<=r<2*h[1]*h[1]*h[2]*h[4]**2 and nt>0
  for _ in range(nt):
   a,b=struct.unpack_from('<2I',d,pos);pos+=8;assert 0<=a<b<=h[3];tr.append((a,b))
  for _ in range(nd):
   j,a,b=B.unpack_from(d,pos);pos+=12;assert 0<=j<2*h[1]*h[1]*h[2]*h[4]**2 and 0<=a<b<=h[3];deps.append((j,a,b))
  bs.append((r,tr,deps,d[start:pos]))
 assert pos==len(d)
 return h,bs
def mask(a,b):return ((1<<(b-a))-1)<<a
def collect(tr):
 m=0
 for a,b in tr:
  v=mask(a,b);assert not m&v;m|=v
 return m
h,bs=read(seed);P=defaultdict(int);W=defaultdict(int)
for r,tr,ds,raw in bs:
 m=collect(tr);assert not P[r]&m;P[r]|=m;W[r]|=m
 for j,a,b in ds:W[j]|=mask(a,b)
W[h[7]]|=mask(h[8],h[8]+1)
def missing():return sum((v&~P[r]).bit_count()for r,v in W.items())
before=missing();orig=len(bs);rejected=0;gain=0
allowed=defaultdict(int);A0={r:v for r,v in W.items()}
for line in Path(seed+'.allowed').read_text().splitlines():
 r,a,b=map(int,line.split());allowed[r]|=mask(a,b)
assert all(v&~allowed[r]==0 for r,v in W.items())
for p in pools:
 ph,pb=read(p);assert ph[:-1]==h[:-1]
 logs=Path(str(Path(p).with_suffix(''))+'.audit.log').read_text().splitlines();assert len(logs)==len(pb)
 for i,((r,tr,ds,raw),log)in enumerate(zip(pb,logs)):
  k,id,ok,nt,nd,weight=map(int,log.split());assert (k,id,nt,nd)==(i,r,len(tr),len(ds)) and ok in [0,1] and weight==sum(b-a for a,b in tr)
  if not ok:rejected+=1;continue
  m=collect(tr);assert m&~W[r]==0 and not m&P[r]
  assert all(mask(a,b)&~allowed[j]==0 for j,a,b in ds)
  for j,a,b in ds:W[j]|=mask(a,b)
  P[r]|=m;gain+=weight;bs.append((r,tr,ds,raw))
new=sum((v&~A0.get(r,0)).bit_count()for r,v in W.items());assert before+new-missing()==gain
with open(out,'wb')as f:
 f.write(H.pack(*h[:-1],len(bs)))
 for _,_,_,b in bs:f.write(b)
print(json.dumps(dict(seed=seed,original_blocks=orig,new_blocks=len(bs)-orig,rejected=rejected,gain=gain,missing_before=before,missing_after=missing(),new_demand=new)))
