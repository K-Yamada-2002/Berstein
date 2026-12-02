# Recover the exact demand computation

Restore `sharp11-two-more` into a fresh work folder, then build
`restartable-deps.cpp` with C++17 and `-O3`. Its inputs are
`candidate.dat`, the restored `validated.bin`, and a demand bitmap
created from the chain `logs/sharp11-final-chain.json`. Set exactly
the Boolean offsets in each contiguous atom run. Each chain row
contains the atom start type, flat start offset, and final type as its
last three entries. For a work folder whose graph and seed are already
hash-verified:

```sh
python3 - candidate.dat validated.bin root-demand.bin CHAIN.json <<'PY'
from pathlib import Path
import sys,json
g,seed,out,chain=sys.argv[1:]
s=Path(seed).read_bytes(); d=bytearray(len(s))
for x in json.load(open(chain))["chain"]:
  a,i,b=x[-3:]; n=b-a+1
  assert all(s[i:i+n]) and len(s[i:i+n])==n
  d[i:i+n]=bytes([1])*n
Path(out).write_bytes(d)
PY
SCOPE_CHECKPOINT=stage1.state ./restartable candidate.dat validated.bin root-demand.bin 1200 stage1 regular
SCOPE_RESUME=stage1.state SCOPE_CHECKPOINT=stage2.state ./restartable candidate.dat validated.bin root-demand.bin 6000 stage2 regular
```

A return code of 3 means not all reachable demands have been checked;
it is expected at a cap and is not a successful interval result.
The limit is **total accumulated cells**, not extra iterations.
The state stores exact search data but is not a proof artifact. The
temporary host state is not required for reconstruction. Independently
replay the eventual final closed bitmap from scratch. Do not start the
same search twice over one writable directory.
