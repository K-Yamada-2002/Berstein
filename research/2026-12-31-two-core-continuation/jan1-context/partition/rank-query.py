"""Exact on-demand rank bands from immutable old chart tables.
Each layer is sorted by row; index unsigned 32-bit offsets losslessly.
No change to rank semantics or trust boundary."""
from pathlib import Path
from array import array
from bisect import bisect_left
from functools import lru_cache
import mmap
root=Path('../rescache/state')
ROW_COUNT=1478232
# Build once on init. File byte-offset bounds and sorted row order checked.
def index():
 out=Path('rank-index');out.mkdir(exist_ok=True)
 p=out/'rows.idx'
 if not p.exists():
  a=array('I');off=0
  with (root/'rows').open('rb')as f:
   for l in f:a.append(off);off+=len(l)
  assert len(a)==ROW_COUNT and off==(root/'rows').stat().st_size
  with p.open('wb')as g:a.tofile(g)
 for filename in ('lowres','bres'):
  p=out/(filename+'.done')
  if p.exists():continue
  off=0;ids={};offs={}
  with (root/filename).open('rb')as f:
   for l in f:
    s,i,*_=l.split(None,2);s=int(s);i=int(i)
    assert 1<=s<=18 and 0<=i<ROW_COUNT
    X=ids.setdefault(s,array('I'));Y=offs.setdefault(s,array('I'))
    assert not X or X[-1]<i
    X.append(i);Y.append(off);off+=len(l)
  assert off==(root/filename).stat().st_size
  for s,X in ids.items():
   with (out/f'{s}.ids').open('wb')as g:X.tofile(g)
   with (out/f'{s}.offs').open('wb')as g:offs[s].tofile(g)
  p.write_text('complete\n')
index()
files={name:(root/name).open('rb')for name in ('rows','lowres','bres')}
mm={k:mmap.mmap(v.fileno(),0,access=mmap.ACCESS_READ)for k,v in files.items()}
def readidx(name):
 p=Path('rank-index')/name;a=array('I')
 with p.open('rb')as f:a.fromfile(f,p.stat().st_size//4)
 return a
O=readidx('rows.idx');layers=[(readidx(f'{s}.ids'),readidx(f'{s}.offs'))for s in range(1,19)]
def bands_at(name,off,skip):
 raw=mm[name][off:mm[name].find(b'\n',off)]
 v=list(map(int,raw.split()[skip:]));assert len(v)%2==0
 return zip(v[::2],v[1::2])
@lru_cache(maxsize=50000)
def ranks(i):
 assert 0<=i<ROW_COUNT
 R=bytearray(208)
 for a,b in bands_at('rows',O[i],0):
  assert 0<=a<b<=208;R[a:b]=bytes([1])*(b-a)
 for s,(ids,offs) in enumerate(layers,1):
  k=bisect_left(ids,i)
  if k<len(ids)and ids[k]==i:
   for a,b in bands_at('lowres'if s<=4 else 'bres',offs[k],2):
    assert all(v==s for v in R[a:b]);R[a:b]=bytes([s+1])*(b-a)
 return R
if __name__=='__main__':
 assert ranks(1289870)[204]==5 and ranks(763269)[193]==4
 print('rank index checked',sum(v[0].__len__()for v in layers))
