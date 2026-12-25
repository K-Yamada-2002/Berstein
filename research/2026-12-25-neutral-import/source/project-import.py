"""Freeze imported block list and the initial masks on exactly its rows."""
import struct,json,sys
from pathlib import Path
from hashlib import sha256
seed,merged,dest=map(Path,sys.argv[1:4])
dest.mkdir(parents=True,exist_ok=True)
def records(p):
 d=p.read_bytes();head=struct.unpack_from('<7I',d);at=28
 for k in range(head[-1]):
  r,nt,nd=struct.unpack_from('<3I',d,at);end=at+12+8*nt+12*nd
  t=struct.unpack_from('<'+'I'*2*nt,d,at+12);z=struct.unpack_from('<'+'I'*3*nd,d,at+12+8*nt)
  yield r,list(zip(t[::2],t[1::2])),list(zip(z[::3],z[1::3],z[2::3])),d[at:end]
  at=end
 assert at==len(d)
h1=struct.unpack('<7I',seed.open('rb').read(28));h2=struct.unpack('<7I',merged.open('rb').read(28));assert h1[:6]==h2[:6]
original=list(records(seed));new=list(records(merged));assert [r[-1]for r in new[:h1[-1]]]==[r[-1]for r in original]
added=new[h1[-1]:];assert len(added)==616
touch={r for r,_,_,_ in added}|{j for _,_,z,_ in added for j,_,_ in z}
w={};p={}
def put(M,r,a,b):M[r]=M.get(r,0)|(((1<<(b-a))-1)<<a)
put(w,93411,87,88)
for r,t,z,_ in original:
 for a,b in t:put(w,r,a,b);put(p,r,a,b)
 for j,a,b in z:put(w,j,a,b)
assert sum(v.bit_count()for v in w.values())==2798379 and sum(v.bit_count()for v in p.values())==408970
out=struct.pack('<7I',*h1[:6],len(added))+b''.join(r[-1]for r in added)
(dest/'imports.bin').write_bytes(out)
(dest/'initial-projected-masks.tsv').write_text(''.join(f'{i} {w.get(i,0):x} {p.get(i,0):x}\n'for i in sorted(touch)))
print(dict(rows=len(touch),blocks=len(added),seed_header=h1,imports_sha256=sha256(out).hexdigest()))
