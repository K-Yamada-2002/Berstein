import struct,json,sys
from collections import defaultdict
from pathlib import Path
a=Path(sys.argv[1]).read_bytes();head=list(struct.unpack_from('<10I',a));D=head[3];n=head[-1];root,ra=head[-3:-1];p=40;P=defaultdict(int);W=defaultdict(int);bad=defaultdict(int);badrows=set();B=[]
def mask(a,b):return ((1<<(b-a))-1)<<a
for l in Path(sys.argv[2]).read_text().splitlines():
 r,a0,b,*_=map(int,l.split());bad[r]|=mask(a0,b)
for k in range(n):
 p0=p;r,nt,nd=struct.unpack_from('<3I',a,p);p+=12;tar=0
 for _ in range(nt):
  x,y=struct.unpack_from('<2I',a,p);p+=8;tar|=mask(x,y)
 assert not P[r]&tar and not bad[r]&tar;P[r]|=tar;W[r]|=tar
 ds=defaultdict(int)
 for _ in range(nd):
  j,l,h=struct.unpack_from('<3I',a,p);p+=12;ds[j]|=mask(l,h);W[j]|=mask(l,h)
 B.append((r,tar,ds,a[p0:p]))
assert p==len(a);W[root]|=mask(ra,ra+1)
out=[];removed=0;removedatoms=0;treq=defaultdict(int)
for r,tar,ds,b in B:
 if any(v&bad[j]for j,v in ds.items()):
  removed+=1;removedatoms+=tar.bit_count();treq[r]|=tar;badrows.add(r)
 else:out.append(b)
head[-1]=len(out);Path(sys.argv[3]).write_bytes(struct.pack('<10I',*head)+b''.join(out))
def runs(x):
 k=0
 while x:
  a=(x&-x).bit_length()-1;k=a
  while x>>k&1:k+=1
  yield a,k;x&=~mask(a,k)
# Retain prior desired donor set less proven unreachable atoms for exact
# recapture. It is not a certified table; all newly used donors become obligations.
Path(sys.argv[3]+'.allowed').write_text(''.join(f'{r} {l} {h}\n'for r,v in W.items()for l,h in runs(v&~bad[r])))
Path(sys.argv[3]+'.targets').write_text(''.join(f'{r} {l} {h}\n'for r,v in treq.items()for l,h in runs(v)))
print(json.dumps(dict(original=n,retained=len(out),removed=removed,removed_atoms=removedatoms,removed_rows=len(badrows),negative_atoms=sum(v.bit_count()for v in bad.values()),affected_root=bool(treq[root]>>ra&1))))
