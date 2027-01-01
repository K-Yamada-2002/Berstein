"""Extend the independently replayed 4498 bank, verify new rank headers.
Run in the raw checkpoint working directory. Does not itself check trees."""
from pathlib import Path as P
from collections import defaultdict
import hashlib,json
old=P('bank-plus11.txt').read_text().splitlines()
add=P('rank05-last-protect2.success.jobs').read_text().splitlines()
assert len(old)==4498 and len(add)==1 and not set(old)&set(add)
assert P('rank05-last-protect2.lean.exit').read_text().strip()=='0'
P('bank-plus12.txt').write_text('\n'.join(sorted(old+add,key=lambda l:tuple(map(int,l.split()[:2]))))+'\n')
head=P('bank-plus11.headers').read_text().splitlines()
extra=[l for l in P('rank05-last-protect2.trace').read_text().splitlines()if l.startswith(('J ','A '))]
assert len(extra)==3097
allh=head+extra
keys=set(tuple(l.split()[1:]) for l in allh)
assert len(allh)==23302 and len(keys)==20559
P('bank-plus12.headers').write_text('\n'.join(allh)+'\n')
req=defaultdict(set)
for l in extra:
    _,i,z,*_=l.split();req[int(i)].add(int(z))
actual={}
for l in P('../restore/data19/first19.txt').open():
    t=l.split(maxsplit=2);k,i=map(int,t[:2])
    if i not in req:continue
    v=list(map(int,t[2].split()))
    bands=list(zip(v[::2],v[1::2]))
    for z in req[i]:
        if any(a<=z<b for a,b in bands):
            assert (i,z) not in actual
            actual[i,z]=k
M={15,17,18,20,21,22,23,24,25,26,27,28,29,30,32,33,36,39,40,41}
def tracked(i):
    g=i//419//2
    return g//42 in M or g%42 in M
for i,zs in req.items():
    for z in zs:
        if not tracked(i):
            assert (i,z) not in actual
            actual[i,z]=19
bad=[(l,actual.get((int(l.split()[1]),int(l.split()[2])))) for l in extra if actual.get((int(l.split()[1]),int(l.split()[2])))!=int(l.split()[3])]
assert not bad,bad[:5]
sha=lambda p:hashlib.file_digest(P(p).open('rb'),'sha256').hexdigest()
print('headers',len(allh),'unique',len(keys),'new ranks',len(actual))
P('bank-plus12.rank-check.json').write_text(json.dumps({'new_headers':len(extra),'new_distinct_row_atom_pairs':len(actual),'matching_effective_rank_headers':len(extra),'first19_sha256':sha('../restore/data19/first19.txt'),'headers_sha256':sha('bank-plus12.headers')},indent=2)+'\n')
