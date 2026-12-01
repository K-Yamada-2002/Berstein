"""Decode the pinned #44 bitmap container and verify the exact unpacked bytes."""
from base64 import b64decode
from hashlib import sha256
from pathlib import Path
import lzma
import sys

def unpack(src, dest, expected):
    encoded = b"".join(Path(src).read_bytes().split())
    container = lzma.decompress(b64decode(encoded, validate=True))
    count = int.from_bytes(container[:8], "little")
    if count <= 0 or len(container) != 8 + (count + 7) // 8:
        raise ValueError("invalid length in bitmap container")
    table = [bytes((i >> j) & 1 for j in range(8)) for i in range(256)]
    output = b"".join(table[i] for i in container[8:])[:count]
    digest = sha256(output).hexdigest()
    if digest != expected:
        raise ValueError("SHA-256 mismatch for unpacked bitmap")
    Path(dest).write_bytes(output)
    print(f"{count} {output.count(1)} {digest} verified")

if __name__ == "__main__":
    if len(sys.argv) != 5 or sys.argv[1] != "unpack":
        raise SystemExit("usage: pack.py unpack input.b64 output.bin expected-sha256")
    unpack(*sys.argv[2:])
