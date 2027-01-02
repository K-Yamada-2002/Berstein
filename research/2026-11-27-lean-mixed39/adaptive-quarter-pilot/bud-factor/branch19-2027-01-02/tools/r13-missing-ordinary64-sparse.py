from pathlib import Path
import json,hashlib
sample=Path('jan2-tools/r13-missing-ordinary64.trace')
ids=set();ds=0
for l in sample.read_text().splitlines():
 t=l.split()
 if t[0]=='R':ids.add(int(t[1]))
 elif t[0] in ('E','S','P'):pass
 elif t[0]=='B':_,i,j,sign,*rest=t; sign=int(sign)
 elif t[0] in ('D','C'):
  _,w,v,di,dj,f,h,lo,hi,*rest=t;di,dj,f,h=map(int,(di,dj,f,h));ds+=1
  p=(sign+(0 if w=='-' else len(w))+(0 if v=='-' else len(v)))%2
  for k in range(f,h+1):
   a,b=(di,dj)if k<0 else(dj,di)
   ids.add((2*(a*56+b)+p+1)*419-(-k if k<0 else k+1))
 else:raise ValueError(t)
assert [int(l.split()[1])for l in sample.read_text().splitlines()if l.startswith('R ')]==list(map(int,Path('jan2-tools/r13-prefix-missing.ids').read_text().split()))
assert ds>0 and max(ids)<2627968
out=Path('jan2-tools/r13-missing-ordinary64.sparse')
with Path('r13/rows.round34').open()as f,out.open('w')as g:
 for i,l in enumerate(f):
  if i in ids:g.write(str(i)+' '+l.strip()+'\n');ids.remove(i)
  if not ids:break
assert not ids
print(json.dumps({'donors':ds,'sparse_rows':sum(1 for _ in out.open()),'sparse_sha256':hashlib.file_digest(out.open('rb'),'sha256').hexdigest(),'sample_sha256':hashlib.file_digest(sample.open('rb'),'sha256').hexdigest()}))
