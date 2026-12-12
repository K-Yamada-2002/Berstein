"""Decode index-order Boolean rows and verify the raw byte hash."""
from base64 import b64decode
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import lzma,sys
import numpy as np

source,dst,expected=sys.argv[1:]
encoded=b"".join(Path(source).read_bytes().split())
packed=BytesIO(b64decode(encoded,validate=True))
digest=sha256()
with lzma.LZMAFile(packed,mode="rb") as inp,open(dst,"wb") as out:
    h=inp.read(8)
    assert len(h)==8
    n=int.from_bytes(h,"little")
    assert n==259868800
    written=setbits=0
    while written<n:
        k=min(n-written,1<<21)
        block=inp.read((k+7)//8)
        assert len(block)==(k+7)//8
        v=np.unpackbits(np.frombuffer(block,dtype=np.uint8),bitorder="little")
        assert not v[k:].any()
        v=v[:k]
        data=v.tobytes(); digest.update(data)
        setbits+=int(v.sum());written+=k
        if setbits and v.any():
            out.write(data)
        else:
            out.seek(k,1)
    assert inp.read(1)==b""
    out.truncate(written)
assert digest.hexdigest()==expected
assert setbits==3613048
print(f"{n} {setbits} {expected} verified")
