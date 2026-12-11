import sys,json,re
from pathlib import Path
L,J,n,P=sys.argv[1:];n,J=int(n),int(J)
s=[json.loads(Path(f'{L}.{i}.jsonl').read_text().splitlines()[-1])for i in range(J)]
assert all(x['geometry_range']==[i*n//J,(i+1)*n//J] for i,x in enumerate(s))
assert sum(x['adopted_rows'] for x in s)==Path(P).read_bytes().count(1)
f=[]
for j,x in enumerate(s):
    a=Path(f'{L}.{j}.err').read_text().splitlines()
    assert len(a)==x['failed_cells']
    for l in a:
        m=re.fullmatch(r'uncovered adopted row\(s\): geometry=(\d+) bin=(-?\d+) types=((?:\d+,)+) vertices=(\d+)',l)
        assert m,l
        f.extend((int(m[1]),int(m[2]),int(i)) for i in m[3].split(',') if i)
print(json.dumps(dict(rows=sum(x['adopted_rows'] for x in s),counts=[x['failed_cells'] for x in s],fail=f,passed=not f),separators=(',',':')))
