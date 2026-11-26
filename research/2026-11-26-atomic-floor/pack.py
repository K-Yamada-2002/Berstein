"""Convert a private provisional Boolean checkpoint to/from text."""
from pathlib import Path
from hashlib import sha256
from base64 import b64encode,b64decode
import lzma,sys
action,src,dst=sys.argv[1:4]
src,dst=Path(src),Path(dst)
if action=='pack':
 r=src.read_bytes()
 assert r.count(0)+r.count(1)==len(r)
 z=bytearray((len(r)+7)//8)
 for i,k in enumerate(r):z[i//8]|=k<<(i%8)
 raw=lzma.compress(len(r).to_bytes(8,'little')+z,preset=6)
 s=b64encode(raw).decode('ascii')
 dst.write_text('\n'.join(s[i:i+88] for i in range(0,len(s),88))+'\n')
elif action=='unpack':
 z=lzma.decompress(b64decode(b''.join(src.read_bytes().split()),validate=True))
 n=int.from_bytes(z[:8],'little')
 assert n>0 and len(z)-8==(n+7)//8
 chunks=[bytes((v>>j)&1 for j in range(8)) for v in range(256)]
 r=b''.join(chunks[v] for v in z[8:])[:n]
 expected=sys.argv[4]
 assert sha256(r).hexdigest()==expected
 dst.write_bytes(r)
else:raise ValueError(action)
print(len(r),r.count(1),sha256(r).hexdigest(),len(raw) if action=='pack' else 'verified')
