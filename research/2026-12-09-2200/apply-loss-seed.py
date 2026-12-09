"""Replay only a heuristic's recorded losses, not its witness choices."""
import json,hashlib,lzma,struct,sys
from pathlib import Path
meta,arch,graph,source,target=map(Path,sys.argv[1:])
m=json.loads(meta.read_text())
def sha(x):return hashlib.sha256(x).hexdigest()
p=arch.read_bytes()
assert sha(p)==m['delta_sha256_xz']
r=lzma.decompress(p)
assert sha(r)==m['delta_sha256_uncompressed'] and len(r)==4*m['lost']
assert sha(graph.read_bytes())==m['candidate']
a=bytearray(source.read_bytes());assert sha(a)==m['source']
i=-1
for (d,) in struct.iter_unpack('<I',r):
 assert d>0
 i+=d;assert i<len(a) and a[i]==1
 a[i]=0
assert sha(a)==m['admissible']
with target.open('xb') as f:f.write(a)
print(f"Applied {m['lost']} heuristic losses; NOT a proof.")
