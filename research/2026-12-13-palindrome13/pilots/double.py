from pathlib import Path
import sys
# Double every bit and expand each run by one new cell in either direction.
m = (1 << 128) - 1
chunk = [sum(3 << (2*j) for j in range(8) if i >> j & 1).to_bytes(2,'little')
         for i in range(256)]
data = Path(sys.argv[1]).read_bytes()
with open(sys.argv[2],"wb") as f:
    for i in range(0,len(data),8):
        z = int.from_bytes(b''.join(chunk[c] for c in data[i:i+8]),"little")
        f.write(((z | z << 1 | z >> 1) & m).to_bytes(16,"little"))
