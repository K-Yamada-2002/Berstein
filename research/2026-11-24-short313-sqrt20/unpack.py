"""Restore the frozen 18-state mask, LSB-first packed."""
import base64, hashlib, lzma, sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:])
z=lzma.decompress(base64.b64decode(b"".join(src.read_bytes().split()),validate=True))
assert len(z)==364176
lookup=[bytes((b>>i)&1 for i in range(8)) for b in range(256)]
a=b"".join(lookup[x] for x in z)
assert len(a)==2913408 and a.count(1)==2131652
assert hashlib.sha256(a).hexdigest()=="ad37228981e9a6c8ef275255224df159ad3538007fb5b970b5353e01bcc3207d"
dst.write_bytes(a)
