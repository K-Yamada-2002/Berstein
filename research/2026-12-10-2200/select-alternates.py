import sys,json
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
from itertools import groupby
D=Path(sys.argv[1]);full=json.loads((D/'entry.json').read_text())
if not full['chain']:raise SystemExit(0)
L=full['guard_floor']; H=full['upper']; cap=int(sys.argv[2])
C=[v for v in json.loads((D/'choices.json').read_text()) if v[0]==L and v[1]==H]
# Small row demand first, different paired state and bin next.
C.sort(key=lambda q:(q[8]-q[6]+1,abs(q[5]),len(q[2])+len(q[3])))
seen={tuple(full['chain'][0][4:6])}
seed=(D/'seed.bin').stat().st_size
print(len(C),Counter(v[8]-v[6]+1 for v in C),flush=True)
for j,q in enumerate(C):
 g,k,i,id,h=q[4:9]
 if (g,k) in seen:continue
 seen.add((g,k))
 out=D/f'alt{len(seen)-2:02}'
 out.mkdir(exist_ok=True)
 (out/'entry.json').write_text(json.dumps(dict(guard_floor=L,upper=H,chain=[q]))+'\n')
 mask=bytearray(seed);mask[id:id+h-i+1]=b'\1'*(h-i+1)
 (out/'demand.bin').write_bytes(mask)
 if len(seen)-1==cap:break
