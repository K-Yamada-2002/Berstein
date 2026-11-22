"""Restore the frozen fixed-family mask; order is LSB-first per packed byte."""
import base64
import hashlib
import lzma
import pathlib
import sys
src, dst = map(pathlib.Path, sys.argv[1:])
raw = lzma.decompress(base64.b64decode(b''.join(src.read_bytes().split()), validate=True))
assert len(raw) == 1011600
lookup = [bytes((x >> b) & 1 for b in range(8)) for x in range(256)]
mask = b''.join(lookup[x] for x in raw)
assert sum(mask) == 5851660
assert len(mask) == 8092800 and mask[58917] == 1
assert hashlib.sha256(mask).hexdigest() == 'd941b01198df9309b40c824ad67a9736825576cae3387e680b3769aa7243a644'
dst.write_bytes(mask)
