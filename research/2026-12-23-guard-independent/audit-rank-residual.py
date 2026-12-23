"""Independently validate the saved row residual and rank-based match bound.

Run from this repository after rank-residual.txt.xz is captured by exact hash.
The geometry subaudit recomputes relative-width envelopes by direct CF
composition; we do not invoke reach.bound.
"""
from pathlib import Path
from collections import defaultdict
from functools import cache
from fractions import Fraction as F
import hashlib,json,lzma,runpy
here=Path(__file__).resolve().parent
residual=here/'rank-residual.txt.xz'
raw=lzma.decompress(residual.read_bytes())
official=json.loads((here.parent/'2026-12-23-guard/verification.json').read_text())
assert hashlib.sha256(raw).hexdigest()==official['residual_sha256']
P={17:'3132',36:'3132',30:'1323',32:'3231',41:'3231',33:'2313'}
layers={i:{} for i in range(6,14)}
def subset(r,s):
    j=0
    for a,b in r:
        while j<len(s) and s[j][1]<=a:j+=1
        if j==len(s) or not(s[j][0]<=a<b<=s[j][1]):return False
    return True
for line in raw.decode("ascii").splitlines():
    rank,row,*rr=map(int,line.split())
    assert rank in layers and row not in layers[rank]
    assert len(rr)%2==0 and rr
    pairs=list(zip(rr[::2],rr[1::2]))
    assert all(0<=a<b<=208 for a,b in pairs)
    assert all(b<c for (a,b),(c,d) in zip(pairs,pairs[1:]))
    g,k=divmod(row,419); i,j=divmod(g//2,42)
    assert i in P or j in P
    assert 0<=row<2*42*42*419
    layers[rank][row]=pairs
for j,layer in enumerate(official['strategy']['layers'],1):
    if j<6:continue
    seq=layers[j]
    assert len(seq)==layer['incomplete']
    assert sum(b-a for r in seq.values() for a,b in r)==layer['missing']
    if j>6:
        assert all(i in layers[j-1] and subset(r,layers[j-1][i]) for i,r in seq.items())
# Layer-six residual must be a subset of original table; then all
# later layers are subsets by the preceding descending checks.
with lzma.open(here.parent/'2026-12-20-width/hazel.txt.xz','rt') as stream:
    for i,line in enumerate(stream):
        if i in layers[6]:
            rr=list(map(int,line.split()))
            assert subset(layers[6][i],list(zip(rr[::2],rr[1::2])))
print('residual hash, raw runs, descent and counts independently checked',flush=True)
# Direct CF-width calculation returns the independently computed
# start/exit maps, along with exact ratio cuts used in the chart.
g=runpy.run_path(str(here/'audit-period-geometry.py'))
starts=g['start_']; exits=g['exit_']; cuts=g['cuts']; cyc='2313'*12
maxfirst=max(z for (t,b,z),h in starts.items() if h>=cuts[0])
assert maxfirst<=7
found={}
for rank in range(1,14):
    if rank<=7:
        hits={z for (t,b,z),h in starts.items() if h>=cuts[0]}
    else:
        hits=set()
        for row in layers[rank-1]:
            g,k=divmod(row,419); i,j=divmod(g//2,42)
            # Independently use the physical ratio: dominant arm/other
            # >=reciprocal(upper cut), and other/dominant >=lower cut.
            for t,b,low in [(i,j,1/cuts[k+1]),(j,i,cuts[k])]:
                hits.update(z for z in range(2,maxfirst+1) if starts.get((t,b,z),0)>=low)
    found[rank]=sorted(hits)
assert all(found[j]==official['trace']['by_rank'][str(j)][0] for j in found)
assert max(found[12])<=6 and max(found[13])<=4
@cache
def bound(p,j):
    assert p+j<=18
    phase=cyc[p:p+4]
    n=max(exits.get((i,j),0) for i,w in P.items() if w==phase)
    return max([p+n]+[bound(p+a,k) for k in range(1,j) for a in range(j-k+1)])
worst={j:max([9]+[bound(s,j) for s in found[j]]) for j in found}
assert max(worst.values())==19
assert max(worst.values())==official['trace']['maximum']
assert max(bound(3,j) for j in range(1,14))<20
print('independent residual-derived entry lengths',found)
print('independent abstract-phase rank maximum',worst, max(worst.values()))
