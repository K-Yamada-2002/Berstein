import json
from pathlib import Path
p=Path(__file__).resolve().parent
m=json.load(open(p/'machine-input.json'));r=json.load(open(p/'rules-input.json'))
adj=m['edges'];N=len(adj);assert N==34
codes={(i,x[1]+x[2]+x[3]+t)for x,z in zip(r['original'],r['expansions'])for i,t in z}
assert len(codes)==29 and sorted([list(x)for x in codes])==r['codes']
assert all(i in x[0]for x,z in zip(r['original'],r['expansions'])for i,t in z)
def rec(dest,s,fun):
    st=set(fun)-{-1}
    if dest not in st:return
    if st=={dest}:yield s;return
    assert len(s)<12
    for d in range(3):
        f=tuple(-1 if adj[i][d]<0 else fun[adj[i][d]]for i in range(N))
        yield from rec(dest,str(d+1)+s,f)
extra={s+w for i,w in codes for s in rec(i,'',tuple(range(N)))}
assert len(extra)==60 and sorted(extra)==json.load(open(p/'input.json'))['extra']
print(json.dumps(dict(codes=len(codes),literal_extras=len(extra)),indent=2))
