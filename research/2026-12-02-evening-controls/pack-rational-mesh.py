"""Pack the extra rational spectral witnesses and check their mesh with the base."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import base64,lzma,json,sys
op,folder,*paths=sys.argv[1:];p=Path(folder);p.mkdir(parents=True,exist_ok=True)
if op=='pack':
 base,inputs,*obs=paths
 H={F(r['height'])for r in map(json.loads,Path(base).read_text().splitlines())}
 E={F(r)for r in Path(inputs).read_text().splitlines()}
 D={}
 for f in obs:
  for z in map(json.loads,Path(f).read_text().splitlines()):
   if z['status']=='exact-positive':D[F(z['height'])]={k:z[k]for k in ('status','height','language','prefixes','periods')}
 assert set(D)==E and not H&E
 T=sorted(H|E|{F('4.3736')})
 longest=max((b-a,a,b)for a,b in zip(T,T[1:]));assert longest[0]<=F('0.00065')
 print('width, from, to:',*(str(x)for x in longest),float(longest[0]))
 data=('\n'.join(json.dumps(D[h],sort_keys=True,separators=(',',':'))for h in sorted(D))+'\n').encode()
 text=base64.b64encode(lzma.compress(data,preset=9)).decode()
 P=16000
 for i in range(0,len(text),P):(p/f'witnesses.part-{i//P:03d}').write_text(text[i:i+P]+'\n')
 (p/'metadata.json').write_text(json.dumps(dict(extra=len(D),base=len(H),max_gap_width=str(longest[0]),max_gap_at=list(map(str,longest[1:])),window=['41/10','5467/1250'],parts=(len(text)+P-1)//P,sha256=sha256(data).hexdigest()),indent=2)+'\n')
elif op=='unpack':
 f=Path(paths[0]);j=json.loads((p/'metadata.json').read_text());fs=sorted(p.glob('witnesses.part-*'))
 assert len(fs)==j['parts']
 d=lzma.decompress(base64.b64decode(''.join(z.read_text()for z in fs)));assert sha256(d).hexdigest()==j['sha256']
 assert len({F(json.loads(x)['height']) for x in d.splitlines()})==j['extra']
 f.write_bytes(d)
else:raise ValueError(op)
