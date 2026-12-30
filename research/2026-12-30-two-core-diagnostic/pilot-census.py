"""Bind selected-range receipt to sorted flag census, isolate remaining contexts."""
import json,re
from pathlib import Path
from collections import Counter
from hashlib import sha256
lo,hi=1353000,1354000
selected=[]
with Path('pair.plan').open('rb') as f:
    [next(f) for _ in range(5)];total=0;prev=None;cells=0;prevc=None
    for line in f:
        row=tuple(map(int,line.split()));assert prev is None or prev<row;prev=row;total+=1
        c=row[:2];cells+=c!=prevc;prevc=c
        if lo<=row[0]<hi:selected.append(row)
oldcells=0;prev=None
with Path('../e11/alarms').open() as f:
    next(f);n=int(next(f));[next(f) for _ in range(n)];oldtotal=int(next(f))
    for line in f:
        row=tuple(map(int,line.split()));assert prev is None or prev<row
        oldcells+=prev is None or prev[:2]!=row[:2];prev=row
raw=json.load(open('compact.raw'));assert raw['flags']==total==1167207 and raw['selected']==len(selected)==126
logs=Path('compact.log').read_text().splitlines();unresolved=[tuple(map(int,l.split()[1:])) for l in logs if re.fullmatch(r'unresolved [0-9]+ [0-9]+',l)]
assert len(unresolved)==len(set(unresolved))==raw['unresolved']==14
verified=[];visits=raw['cells']
for p in raw['passes']:
    for i,z,*flags in p['verified']:
        verified.extend((i,z,*r) for r in flags)
    visits-=len(p['verified']);assert visits==p['remaining']
assert visits==len(unresolved);assert set(verified)<=set(selected)
lose=[x for x in selected if x[:2] in unresolved];assert len(lose)==14
rec=Counter((x[2],x[3],x[4]) for x in lose)
for x in lose:assert x[2:]==(1,2,1)
def geometry(row):g,k=divmod(row,419);i,j=divmod(g//2,42);return [i,j,g%2,k]
failed=[]
for line in logs:
    m=re.match(r'uncovered (\d+) (\d+) rule (\d+) via (\d+) (\d+) (\d*)/(\d*) ([01])',line)
    if not m:continue
    i,z,r,p,rank,a,b,swap=m.groups();i,z,r,p,rank,swap=map(int,(i,z,r,p,rank,swap))
    failed.append(dict(target=[i,z,r],parent=p,rank=rank,pair=[a,b],swap=swap,parent_geometry=geometry(p),target_geometry=geometry(i)))
assert len(failed)==14
assert all(geometry(x[0])[:3]==[38,18,1] for x in lose)
print(json.dumps(dict(old_flags=oldtotal,old_cells=oldcells,new_flags=total,new_cells=cells,selected=len(selected),first_deferred=raw['refused'],unresolved=lose,pass_remaining=[p['remaining'] for p in raw['passes']],accepted=len(selected)-len(lose),failed=failed,raw_sha256=sha256(Path('compact.raw').read_bytes()).hexdigest()),indent=2))
