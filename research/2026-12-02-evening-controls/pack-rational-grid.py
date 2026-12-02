"""Pack or reconstruct exact rational witnesses independently of any coverage table."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from itertools import product
import base64,lzma,json,sys
op,folder,*paths=sys.argv[1:];p=Path(folder);p.mkdir(parents=True,exist_ok=True)
expected={F(i,q)for q in range(1,65)for i in range(4*q,5*q+1)if F('4.1')<=F(i,q)<=F('4.3736')}
if op=='pack':
    by={}
    for f in paths:
        for line in Path(f).read_text().splitlines():
            z=json.loads(line)
            if z['status']!='exact-positive':continue
            by[F(z['height'])]={k:z[k]for k in ('status','height','language','prefixes','periods')}
    assert expected==set(by)
    data=('\n'.join(json.dumps(by[h],sort_keys=True,separators=(',',':'))for h in sorted(by))+'\n').encode()
    text=base64.b64encode(lzma.compress(data,preset=9)).decode()
    P=16000
    for i in range(0,len(text),P):(p/f'witnesses.part-{i//P:03d}').write_text(text[i:i+P]+'\n')
    (p/'metadata.json').write_text(json.dumps(dict(count=len(by),window=['41/10','5467/1250'],max_reduced_denominator=64,parts=(len(text)+P-1)//P,sha256=sha256(data).hexdigest()),indent=2)+'\n')
elif op=='unpack':
    f=Path(paths[0]);j=json.loads((p/'metadata.json').read_text());fs=sorted(p.glob('witnesses.part-*'))
    assert len(fs)==j['parts']
    data=lzma.decompress(base64.b64decode(''.join(z.read_text()for z in fs)))
    assert sha256(data).hexdigest()==j['sha256']
    hs=[F(json.loads(x)['height'])for x in data.splitlines()]
    assert set(hs)==expected and len(hs)==j['count']==len(expected)
    f.write_bytes(data)
else:raise ValueError(op)
