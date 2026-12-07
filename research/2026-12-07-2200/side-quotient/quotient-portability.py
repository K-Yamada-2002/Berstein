"""A quotient row inherits closure iff some source bit has portable proof.
For all other quotient rows run the independent stock checker directly.
This command computes the exact disjoint partition, not a closure proof."""
from hashlib import file_digest
from pathlib import Path
import sys,json,numpy as np
n,q=map(Path,sys.argv[1:])
z=json.loads((q/'source-map.json').read_text())
N,Q=z['source_states'],z['states'];m=z['source_to_quotient']
orig=np.memmap(n/'closed.bin',mode='r',dtype='u1').reshape(N,N,-1)
bits=np.memmap(n/'affected.bin',mode='r',dtype='u1').reshape(orig.shape)
A=np.memmap(q/'stock-quotient.bin',mode='w+',dtype='u1',shape=(Q,Q,orig.shape[-1]));A[:]=0
P=np.zeros_like(A)
for i,u in enumerate(m):
 for j,v in enumerate(m):
  assert np.all(bits[i,j]<=orig[i,j]) and np.max(orig[i,j])<=1
  A[u,v]|=orig[i,j];P[u,v]|=(orig[i,j]-bits[i,j])
A.flush()
B=np.memmap(q/'affected-quotient.bin',mode='w+',dtype='u1',shape=A.shape);B[:]=A-P;B.flush()
def sha(p):return file_digest(p.open('rb'),'sha256').hexdigest()
print(json.dumps(dict(source_states=N,quotient_states=Q,
                  source_rows=int(np.count_nonzero(orig)),source_direct=int(np.count_nonzero(bits)),
                  quotient_rows=int(np.count_nonzero(A)),quotient_portable=int(np.count_nonzero(P)),
                  quotient_direct=int(np.count_nonzero(B)),
                  raw_bytes_sha256={f:sha(n/f)for f in ('candidate.dat','closed.bin','affected.bin')},
                  quotient_bytes_sha256={f:sha(q/f)for f in ('candidate.dat','source-map.json','stock-quotient.bin','affected-quotient.bin')}),indent=2))
