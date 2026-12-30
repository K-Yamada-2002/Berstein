from pathlib import Path
import json
D=set(tuple(map(int,t.split())) for t in Path('../../reserved/research/2026-12-29-reserved/cells.txt').read_text().splitlines()); affected={p for p in D if 16 in divmod(p[0]//838,42)}; assert not affected
C0={tuple(map(int,l.split()[:2])) for l in Path('../holes').read_text().splitlines()}; C={tuple(map(int,l.split()[:2])) for l in Path('../selected').read_text().splitlines()}; A=set()
with Path('../alarms').open() as f:
 next(f); n=int(next(f)); specs=[next(f).split() for _ in range(n)]; next(f)
 for line in f:
  i,z,h,k,j=map(int,line.split());
  if j==-1 or (k==0 and specs[j][-3]=='-'):A.add((i,z))
S=lambda x:{p for p in x if 16 in divmod(p[0]//838,42)}
assert len(S(C0|A))==len(S(C|A))==268 and S(C|A)==S(C0|A)
print(json.dumps({'state16_reserved_cells':0,'omitted_state16_old':len(S(C0|A)),'omitted_state16_new':len(S(C|A)),'exactly_same':True},indent=2))
