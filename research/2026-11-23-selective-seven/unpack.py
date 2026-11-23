"""Restore the frozen selective-seven mask; bits are packed LSB first."""
import base64
import hashlib
import lzma
from pathlib import Path
import sys
src, dst = map(Path, sys.argv[1:])
packed = lzma.decompress(base64.b64decode(b''.join(src.read_bytes().split()), validate=True))
if len(packed) != 2_176_064:
    raise ValueError("Wrong packed mask length")
lookup = [bytes((x >> i) & 1 for i in range(8)) for x in range(256)]
data = b''.join(lookup[b] for b in packed)
if len(data) != 17_408_512 or sum(data) != 11_828_080 or hashlib.sha256(data).hexdigest() != 'ff6532b136a793792a42e6768289ab3161f752b413f698a44606c286582b59cd':
    raise ValueError("Wrong unpacked adoption mask")
dst.write_bytes(data)
