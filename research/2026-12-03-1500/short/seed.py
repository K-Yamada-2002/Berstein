from pathlib import Path
import sys,json
source=Path(sys.argv[1])
z=json.loads(source.read_text())
P=z['probes'][:int(sys.argv[2])]
if not P:raise SystemExit('no graft binds')
n=z['total_atoms'];used=bytearray(n)
for o in P:used[o['idx']]=1
Path('demand.bin').write_bytes(used)
Path('seed.bin').write_bytes(bytes([1])*n)
print(len(P))
