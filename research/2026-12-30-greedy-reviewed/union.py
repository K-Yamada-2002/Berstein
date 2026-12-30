"""Exact union of earlier and today's proven split bands in the remaining middle."""
from pathlib import Path
from collections import Counter
import sys
base=Path(__file__).resolve().parent
root=Path(sys.argv[1]) if len(sys.argv)>1 else base.parents[1]
old=root/'theory/verified/2026-12-28-ordered-bands/bands.txt'
extra=root/'theory/verified/2026-12-29-deep-bands'
data=base/'data'
Q=10**18
A=4127328*10**12
B=4216371*10**12
def load(p,k):
  lines=p.read_text().splitlines(); b=[tuple(int(x)*k for x in l.split()) for l in lines[1:]]
  assert int(lines[0])==len(b)
  assert all(A<=a<b<=B for a,b in b)
  assert sorted(b)==b
  return b
def collect(intervals):
  v=[]
  for a,b in sorted(intervals):
    if v and v[-1][1]>=a:
      v[-1]=(v[-1][0],max(v[-1][1],b))
    else:v.append((a,b))
  holes=[]; c=A
  for a,b in v:
    if c<a:holes.append((a-c,c,a))
    c=b
  if c<B:holes.append((B-c,c,B))
  w=sum(a for a,_,_ in holes)
  return (len(holes),w,max(holes),420*10**15-w)
orig=load(old,10**6)
deep={}
for p in [extra/'center-wide.cells',extra/'adaptive120.cells']:
  for l in p.read_text().splitlines():
    if l.startswith('CELL '):
      _,a,b,d,*_=l.split()
      deep.setdefault((int(a)*10**6,int(b)*10**6),[]).append(int(d))
assert len(deep)==27 and all(sorted(v)==[1,2] for v in deep.values())
new=[]
for mode in ['normal','long','extend','deep','exit']:
  new+=load(data/(mode+'.txt'),1)
assert len(new)==4464
for name,cells in [('old',orig),('owner',orig+new),('main_before',orig+list(deep)),('combined',orig+list(deep)+new)]:
  print(name,*collect(cells))
assert collect(orig+new)[2][0]<10**13
