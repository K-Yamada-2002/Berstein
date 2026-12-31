from pathlib import Path
from collections import defaultdict
import json,hashlib
root=Path(__file__).resolve().parents[2]
out=Path(__file__).parent
paths=[root/'data19'/f'protect-phase{i}.trace' for i in (1,2,3)]+[root/'lean-current/repair/high-protect16.trace',root/'lean-current/repair/ordinary-one16.trace']
source=root/'data19/first19.txt'
bank=root/'lean-current/repair/bank-plus8.txt'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
keys=set();by_file=[];wanted=defaultdict(set)
with (out/'checked-headers.txt').open('w') as dest:
    for p in paths:
        seen=set()
        for l in p.open():
            if l.startswith(('J ','A ')):
                t=l.split();i,z,r,n=map(int,t[1:5])
                assert 0<=i<1478232 and 0<=z<208 and 1<=r<=19 and n>0 and len(t)==5+2*n
                k=(i,z,r,tuple(t[4:]))
                assert k not in seen
                seen.add(k);keys.add(k);wanted[i].add(z);dest.write(l)
        by_file.append({'file':p.name,'keys':len(seen),'sha256':sha(p)})
ranks={}
with source.open() as f:
    for l in f:
        t=l.split()
        r,i=int(t[0]),int(t[1])
        if i not in wanted:continue
        bands=list(map(int,t[2:]));assert len(bands)%2==0
        for z in wanted[i]:
            if any(a<=z<b for a,b in zip(bands[::2],bands[1::2])):
                assert (i,z) not in ranks
                ranks[i,z]=r
assert all(ranks.get((i,z),19)==r for i,z,r,ds in keys)
roots={(int(t[0]),int(t[1]),tuple(t[2:])) for l in bank.open() if (t:=l.split())}
assert len(roots)==4495 and roots<={(i,z,ds) for i,z,r,ds in keys}
summary=dict(files=by_file,unique_job_keys=len(keys),header_count=sum(x['keys'] for x in by_file),root_count=len(roots),rank_cells=sum(map(len,wanted.values())),rank_cells_in_first=len(ranks),mismatch=0,first19_sha256=sha(source),bank_sha256=sha(bank),headers_sha256=sha(out/'checked-headers.txt'))
(out/'header-pins.json').write_text(json.dumps(summary,indent=2)+'\n')
print(summary)
