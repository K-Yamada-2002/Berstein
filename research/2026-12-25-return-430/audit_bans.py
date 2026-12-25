#!/usr/bin/env python3
"""Independently certify the necessary bans and emit their exact graph input."""
from pathlib import Path
from fractions import Fraction as F
import base64,lzma,sys,hashlib
root=Path(__file__).resolve().parent
raw=lzma.decompress(base64.b64decode(''.join(p.read_text().strip() for p in sorted(root.glob('bans-*.b64'))))).decode()
def matrix_bounds(s):
    a,b,c,d=1,0,0,1
    for k in s:
        a,b,c,d=b,a+int(k)*b,d,c+int(k)*d
    z=[F(a*x+b,c*x+d) for x in (F(1,4),F(4,5))]
    return min(z),max(z)
seen=set(); words=[]
for line in raw.splitlines():
    w,p=line.split();p=int(p)
    assert w[p]=='3' and set(w)<=set('123') and w not in seen
    seen.add(w);words.append(w)
    assert 3+matrix_bounds(w[:p][::-1])[0]+matrix_bounds(w[p+1:])[0]>F(43,10)
assert len(seen)==48011
assert all(w[::-1] in seen for w in seen)
out=''.join(w+'\n' for w in words).encode()
Path(sys.argv[1]).write_bytes(out)
print('bans',len(words),'max length',max(map(len,words)),'SHA256',hashlib.sha256(out).hexdigest())
