"""Raw fixed-table parser and abstract periodic rank arithmetic."""
from pathlib import Path
from functools import cache
import lzma,json
base=Path(__file__).resolve().parent.parent/'2026-12-20-width'
f=base/'hazel.txt.xz'
receipt=json.loads((base/'verification.json').read_text())['hazel']['closure']
tracked={17,36,30,32,41,33}; rows=cells=intervals=atoms=active=activeatoms=0
with lzma.open(f,'rt') as stream:
    for idx,line in enumerate(stream):
        rows+=1; r=list(map(int,line.split())); assert not len(r)%2
        if not r:continue
        cells+=1; g=idx//419//2; i,j=divmod(g,42)
        a0=-1; n=0
        for a,b in zip(r[::2],r[1::2]):
            assert a0<a<b<=208 and a>=0
            a0=b; intervals+=1; n+=b-a
        atoms+=n
        if i in tracked or j in tracked:active+=1; activeatoms+=n
assert rows==42*42*2*419==1478232
assert (cells,intervals,atoms)==(receipt['cells'],receipt['intervals'],receipt['atoms'])
assert (active,activeatoms)==(392184,71423449)
print("raw fixed table",rows,cells,intervals,atoms,'protected',active,activeatoms)
@cache
def worst(p,j):
    assert j>=1 and p+j<=18
    cap=j+(1 if j>=3 or (p,j) in [(17,1),(16,2)] else 2)
    return max([p+cap]+[worst(p+a,k) for k in range(1,j) for a in range(j-k+1)])
starts=[(s,j) for s in range(2,8) for j in range(1,14)
        if (j!=12 or s<=6) and (j!=13 or s<=4)]
assert all(p+j<=18 for p,j in starts)
assert max(worst(p,j) for p,j in starts)==19
assert max(worst(3,j) for j in range(1,14))<=19
print("all possible abstract rank paths",worst.cache_info(),'worst',max(worst(p,j) for p,j in starts))
