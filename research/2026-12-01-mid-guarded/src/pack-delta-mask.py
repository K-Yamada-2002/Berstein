"""Bit-pack a Boolean exploratory mask, optionally against an aligned immutable base."""
import base64,hashlib,lzma,json,sys
from pathlib import Path
import numpy as np
def dig(b):return hashlib.sha256(b).hexdigest()
mode,folder,name,dest,*args=sys.argv[1:]
out=Path(folder);out.mkdir(exist_ok=True,parents=True)
if mode=='pack':
 graph,seed,*known=args
 g=Path(graph).read_bytes();D=Path(seed).read_bytes()
 n,_,L,H,T=map(int,g.split(b'\n',1)[0].split()[1:6])
 assert len(D)==n*n*(H-L+1)*T
 x=np.frombuffer(D,dtype='u1');assert x.max(initial=0)<=1
 base=None
 if known:
  K=Path(known[0]).read_bytes();y=np.frombuffer(K,dtype='u1')
  assert y.size==x.size and y.max(initial=0)<=1
  x=x^y;base=dig(K)
 b=base64.b64encode(lzma.compress(np.packbits(x,bitorder='little').tobytes(),preset=7)).decode()
 chunk=16000
 for j,i in enumerate(range(0,len(b),chunk)):(out/f'{name}.b64.part-{j:03}').write_text(b[i:i+chunk]+'\n')
 m=dict(name=name,parts=(len(b)+chunk-1)//chunk,bytes=len(D),adopted=D.count(1),source=seed,known_mask_sha256=base,
  graph_sha256=dig(g),mask_sha256=dig(D),relative_bins=[L,H],states=n,atoms=T,encoding='lzma/packs-little/xor-optional',
  status='provisional_not_closed')
 (out/f'{name}.json').write_text(json.dumps(m,indent=2)+'\n')
 print(json.dumps(m))
elif mode=='unpack':
 m=json.loads((out/(name+'.json')).read_text())
 P=sorted(out.glob(name+'.b64.part-*'));assert len(P)==m['parts']
 d=lzma.decompress(base64.b64decode(''.join(p.read_text()for p in P)))
 x=np.unpackbits(np.frombuffer(d,dtype='u1'),count=m['bytes'],bitorder='little')
 if m['known_mask_sha256']:
  K=Path(args[0]).read_bytes();assert dig(K)==m['known_mask_sha256']
  x^=np.frombuffer(K,dtype='u1')
  assert len(x)==m['bytes']
 D=x.tobytes();assert dig(D)==m['mask_sha256'] and D.count(1)==m['adopted']
 Path(dest).write_bytes(D)
else:raise ValueError(mode)
