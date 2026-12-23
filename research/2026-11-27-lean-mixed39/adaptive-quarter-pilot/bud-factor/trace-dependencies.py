"""Untrusted convenience: collect all row ids referenced by donor bins.
The Lean checker (not this dependency scan) certifies actual cover rows.
Optional row argument restricts scanning to a single parent.
"""
from pathlib import Path
import sys
trace=Path(sys.argv[1])
root=int(sys.argv[2]) if len(sys.argv)>2 else None
wanted=set()
with trace.open() as f:
    current=None
    sign=None
    for line in f:
        t=line.split()
        if t[0]=='R':
            current=int(t[1])
            if root is None or root==current:
                wanted.add(current)
            continue
        if root is not None and root!=current:continue
        if t[0]=='B':sign=int(t[3])
        if t[0]=='D':
            w,v,i,j,k,l=t[1:7];i,j,k,l=map(int,(i,j,k,l))
            parity=(sign+len(w.replace('-',''))+len(v.replace('-','')))%2
            for x in range(k,l+1):
                wanted.add((2*(i*42+j if x<0 else j*42+i)+parity+1)*419+(x if x<0 else -1-x))
for i in sorted(wanted):print(i)
