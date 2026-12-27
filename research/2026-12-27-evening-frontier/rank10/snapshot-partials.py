"""Preserve only complete newline-terminated records from running shard
files. Identity/partition is checked by the resume driver and independent
audit; a snapshot is never a complete phase receipt."""
from pathlib import Path
from hashlib import sha256
import json,sys
p=Path(sys.argv[1]);items=[]
for f in sorted(p.glob('phase*.part*.txt.tmp')):
 try:data=f.read_bytes()
 except FileNotFoundError:continue
 data=data[:data.rfind(b'\n')+1]
 assert all(len(line.split())==4 and all(w.isdigit() for w in line.split()) for line in data.splitlines())
 name=f.with_suffix('.partial');name.write_bytes(data)
 items.append(dict(file=name.name,records=len(data.splitlines()),sha=sha256(data).hexdigest()))
print(json.dumps(items,indent=2))
